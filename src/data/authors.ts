// 저자 목록. 글을 쓰거나 크게 고친 분은 여기에 한 줄 추가하고,
// 글 frontmatter의 authors에 아래 키(id)를 적어주세요.  예) authors: [nv]
// 목록에 없는 이름을 적어도 그대로 표시되지만, 등록하면 GitHub 프로필로 연결됩니다.
export interface Author {
	name: string;
	/** GitHub 아이디 (있으면 프로필 링크가 걸립니다) */
	github?: string;
	/** 개인 사이트 등 (github보다 우선) */
	url?: string;
}

export const authors: Record<string, Author> = {
	// 공식 교재·활용 가이드의 저자
	nv: { name: 'Project NEUROVERSE' },

	// 기여자
	sihyeon: { name: 'Sihyeon Park', github: 'sevesiz' },
};
