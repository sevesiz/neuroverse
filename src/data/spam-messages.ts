// 2권 1.2 ~ 2.2 에서 함께 쓰는 문자 12개 (원래 사이트 위젯의 값).

/** 1.2 "규칙 vs 예시" — 단어 규칙으로 걸러보는 문자. */
export const ruleMessages: { text: string; spam: boolean }[] = [
	{ text: '[광고] 오늘만 무료 체험! 지금 가입하세요 http://…', spam: true },
	{ text: '이번 주말 전시 무료래! 같이 갈래?', spam: false },
	{ text: '축하합니다!! 경품에 당첨되셨습니다 http://…', spam: true },
	{ text: '회의 자료 링크예요 http://…', spam: false },
	{ text: '고객님 택배가 보관 중입니다. 주소 확인 http://…', spam: true },
	{ text: '택배 잘 받았어 고마워!!', spam: false },
	{ text: '엄마 나 폰 고장나서 이 번호로 연락해', spam: true },
	{ text: '엄마 오늘 좀 늦어. 저녁 먼저 먹어', spam: false },
	{ text: '무료 상품권 받아가세요!!', spam: true },
	{ text: '나 회사 경품 추첨 당첨됐어!! 대박', spam: false },
	{ text: '(광고) 단독 특가 70% 할인 · 수신거부 080', spam: true },
	{ text: '내일 점심 뭐 먹을까', spam: false },
];

/** 1.2 위젯의 단어 조건. match 가 문자에 들어 있으면 스팸으로 봅니다. */
export const spamRules: { label: string; match: string }[] = [
	{ label: "'광고' 포함", match: '광고' },
	{ label: "'무료' 포함", match: '무료' },
	{ label: "'당첨' 포함", match: '당첨' },
	{ label: '링크 포함', match: 'http' },
	{ label: "'!!' 포함", match: '!!' },
];

/** 2.1 / 2.2 에서 쓰는 단서 세 가지. */
export const clueNames = ['광고성 단어', '모르는 번호', '뭔가 하라고 시킴'];

/** 2.1 / 2.2 — 단서가 있으면 1, 없으면 0. clues 순서는 clueNames 와 같습니다. */
export const clueMessages: { text: string; spam: boolean; clues: [number, number, number] }[] = [
	{ text: '[광고] 오늘만 무료 체험! 지금 가입하세요 http://…', spam: true, clues: [1, 1, 1] },
	{ text: '이번 주말 전시 무료래! 같이 갈래?', spam: false, clues: [1, 0, 0] },
	{ text: '축하합니다!! 경품에 당첨되셨습니다 http://…', spam: true, clues: [1, 1, 0] },
	{ text: '회의 자료 링크예요 http://…', spam: false, clues: [0, 0, 0] },
	{ text: '고객님 택배가 보관 중입니다. 주소 확인 http://…', spam: true, clues: [0, 1, 1] },
	{ text: '택배 잘 받았어 고마워!!', spam: false, clues: [0, 0, 0] },
	{ text: '엄마 나 폰 고장나서 이 번호로 연락해', spam: true, clues: [0, 1, 1] },
	{ text: '엄마 오늘 좀 늦어. 저녁 먼저 먹어', spam: false, clues: [0, 0, 1] },
	{ text: '무료 상품권 받아가세요!!', spam: true, clues: [1, 1, 1] },
	{ text: '나 회사 경품 추첨 당첨됐어!! 대박', spam: false, clues: [1, 0, 0] },
	{ text: '(광고) 단독 특가 70% 할인 · 수신거부 080', spam: true, clues: [1, 1, 0] },
	{ text: '택배 기사입니다. 문 앞에 두고 갈게요', spam: false, clues: [0, 1, 0] },
];
