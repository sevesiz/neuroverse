// LayerStack 위젯용 아주 작은 신경망: 입력 2 → (숨은 층 tanh) → 출력 2(softmax), Adam 으로 전체 배치 학습.
// 원래 사이트 위젯과 같은 난수·초기화·학습 순서를 써서 같은 결과(52% / 87% / 100%)가 나옵니다.

export type Point = { x: number; y: number; label: 0 | 1 };
type Layer = { nIn: number; nOut: number; W: number[]; b: number[] };
export type Net = Layer[];
export type Adam = { lr: number; t: number; m: number[]; v: number[] };

/** 시드를 주면 항상 같은 순서로 나오는 난수. */
export function makeRng(seed: number) {
	let s = seed >>> 0 || 1;
	const next = () => {
		s = (s + 1831565813) | 0;
		let e = Math.imul(s ^ (s >>> 15), 1 | s);
		e = (e + Math.imul(e ^ (e >>> 7), 61 | e)) ^ e;
		return ((e ^ (e >>> 14)) >>> 0) / 4294967296;
	};
	const range = (a: number, b: number) => a + (b - a) * next();
	const normal = () => {
		let u = 0;
		let v = 0;
		while (u === 0) u = next();
		while (v === 0) v = next();
		return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
	};
	return { next, range, normal };
}

/** 안쪽 원(label 0)과 바깥 고리(label 1) 점들. */
export function circles(n: number, seed: number, noise: number): Point[] {
	const r = makeRng(seed);
	const pts: Point[] = [];
	for (let i = 0; i < n; i++) {
		const inner = i % 2 === 0;
		const rad = inner ? r.range(0, 0.4) : r.range(0.6, 0.95);
		const a = r.range(0, 2 * Math.PI);
		pts.push({ x: rad * Math.cos(a) + r.normal() * noise, y: rad * Math.sin(a) + r.normal() * noise, label: inner ? 0 : 1 });
	}
	return pts;
}

/** hidden = 0 이면 숨은 층 없이 입력 → 출력. */
export function makeNet(hidden: number, seed: number): Net {
	const sizes = hidden ? [2, hidden, 2] : [2, 2];
	const r = makeRng(seed);
	const net: Net = [];
	for (let k = 0; k < sizes.length - 1; k++) {
		const nIn = sizes[k];
		const nOut = sizes[k + 1];
		const scale = Math.sqrt(1 / nIn);
		net.push({ nIn, nOut, W: Array.from({ length: nIn * nOut }, () => r.normal() * scale), b: Array(nOut).fill(0) });
	}
	return net;
}

/** 층마다의 출력(마지막은 softmax 확률)을 돌려줍니다. */
export function forward(net: Net, x: number, y: number): number[][] {
	const acts: number[][] = [[x, y]];
	net.forEach((L, k) => {
		const inp = acts[acts.length - 1];
		const last = k === net.length - 1;
		const out: number[] = [];
		for (let o = 0; o < L.nOut; o++) {
			let z = L.b[o];
			for (let i = 0; i < L.nIn; i++) z += L.W[o * L.nIn + i] * inp[i];
			out.push(last ? z : Math.tanh(z));
		}
		acts.push(out);
	});
	const z = acts[acts.length - 1];
	const m = Math.max(...z);
	const ex = z.map((v) => Math.exp(v - m));
	const sum = ex.reduce((a, b) => a + b, 0);
	acts[acts.length - 1] = ex.map((v) => v / sum);
	return acts;
}

/** 안쪽(label 0)일 확률. */
export const probInner = (net: Net, x: number, y: number) => forward(net, x, y)[net.length][0];

export function accuracy(net: Net, pts: Point[]) {
	return (
		pts.filter((p) => {
			const o = forward(net, p.x, p.y)[net.length];
			return (o[1] > o[0] ? 1 : 0) === p.label;
		}).length / pts.length
	);
}

export const makeAdam = (lr: number): Adam => ({ lr, t: 0, m: [], v: [] });

/** 전체 점으로 기울기를 구해 Adam 으로 한 번 고칩니다. */
export function trainStep(net: Net, opt: Adam, pts: Point[]) {
	const gW = net.map((L) => Array(L.W.length).fill(0));
	const gb = net.map((L) => Array(L.nOut).fill(0));
	for (const p of pts) {
		const acts = forward(net, p.x, p.y);
		let delta = acts[acts.length - 1].map((v, o) => v - (o === p.label ? 1 : 0));
		for (let k = net.length - 1; k >= 0; k--) {
			const L = net[k];
			const inp = acts[k];
			for (let o = 0; o < L.nOut; o++) {
				gb[k][o] += delta[o] / pts.length;
				for (let i = 0; i < L.nIn; i++) gW[k][o * L.nIn + i] += (delta[o] * inp[i]) / pts.length;
			}
			if (k > 0) {
				const prev: number[] = [];
				for (let i = 0; i < L.nIn; i++) {
					let s = 0;
					for (let o = 0; o < L.nOut; o++) s += L.W[o * L.nIn + i] * delta[o];
					prev.push(s * (1 - inp[i] * inp[i]));
				}
				delta = prev;
			}
		}
	}
	opt.t++;
	const c1 = 1 - 0.9 ** opt.t;
	const c2 = 1 - 0.999 ** opt.t;
	let j = 0;
	const update = (arr: number[], g: number[]) => {
		for (let i = 0; i < arr.length; i++, j++) {
			opt.m[j] = 0.9 * (opt.m[j] || 0) + 0.1 * g[i];
			opt.v[j] = 0.999 * (opt.v[j] || 0) + 0.001 * g[i] * g[i];
			arr[i] -= (opt.lr * (opt.m[j] / c1)) / (Math.sqrt(opt.v[j] / c2) + 1e-8);
		}
	};
	net.forEach((L, k) => {
		update(L.W, gW[k]);
		update(L.b, gb[k]);
	});
}
