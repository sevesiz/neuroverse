// 2권 3.2 "토큰" 위젯 예문. OpenAI 토크나이저(o200k_base)로 실제로 나눈 결과입니다 (원래 사이트 위젯의 값).
// 조각 안의 "␣"는 띄어쓰기, null 은 "글자 하나의 일부"(한 글자가 바이트 단위로 쪼개진 조각)입니다.
export const tokenExamples: { text: string; pieces: (string | null)[] }[] = [
	{ text: 'strawberry', pieces: ['st', 'raw', 'berry'] },
	{ text: 'strawberry에 r이 몇 개야?', pieces: ['st', 'raw', 'berry', '에', '␣r', '이', '␣몇', '␣개', '야', '?'] },
	{ text: 'I love you', pieces: ['I', '␣love', '␣you'] },
	{ text: 'Unbelievable!', pieces: ['Un', 'bel', 'ievable', '!'] },
	{ text: 'ChatGPT', pieces: ['Chat', 'GPT'] },
	{ text: '12345 + 67890', pieces: ['123', '45', '␣+', '␣', '678', '90'] },
	{ text: '안녕하세요', pieces: ['안', '녕하세요'] },
	{ text: '오늘 점심 뭐 먹을까?', pieces: ['오늘', '␣점', '심', '␣뭐', '␣먹', '을', '까', '?'] },
	{ text: '인공지능은 어떻게 작동할까', pieces: ['인', '공지', '능', '은', '␣어떻게', '␣작', '동', '할', '까'] },
	{ text: '딸기', pieces: [null, null, '기'] },
	{ text: 'ㅋㅋㅋㅋㅋㅋ', pieces: ['ㅋㅋ', 'ㅋㅋ', 'ㅋㅋ'] },
];
