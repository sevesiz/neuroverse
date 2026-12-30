import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { docsLoader } from '@astrojs/starlight/loaders';
import { docsSchema } from '@astrojs/starlight/schema';

export const collections = {
	docs: defineCollection({
		loader: docsLoader(),
		schema: docsSchema({
			extend: z.object({
				/** 활용 가이드: 내용(도구·기능·연구)을 마지막으로 확인한 날짜. 6개월이 지나면 경고가 뜹니다. */
				checked: z.coerce.date().optional(),
				/** 글쓴이. src/data/authors.ts 의 id 또는 이름. 예) [nv] */
				authors: z.array(z.string()).optional(),
				/** 글을 고치는 데 도움을 준 사람 (선택). 형식은 authors와 같음 */
				contributors: z.array(z.string()).optional(),
				/** 자료실 글 중 운영자가 직접 정리한 공식 자료이면 true. (교재·활용 가이드는 자동으로 공식) */
				official: z.boolean().optional(),
				/**
				 * 기여 자료(자료실)에서 AI 도움을 받았다면 표시. true 또는 어떤 도움이었는지 짧게.
				 * 예) aiAssisted: "초안 작성 보조"  /  aiAssisted: "번역과 문장 다듬기"
				 */
				aiAssisted: z.union([z.boolean(), z.string()]).optional(),
				/**
				 * 자료실 꼬리표. 자료실 첫 페이지에서 걸러 보기에 쓰입니다. 값은 아래 목록에서만 고르세요.
				 * 예) resource: { kind: 영상, level: 입문, lang: [영어, 한국어 자막], cost: 무료, topics: [기초 이론] }
				 */
				resource: z
					.object({
						kind: z.enum(['강의', '영상', '문서·가이드', '책', '도구', '양식·체크리스트', '정리 노트']),
						level: z.enum(['입문', '중급', '고급']),
						lang: z.array(z.enum(['한국어', '영어', '한국어 자막'])).min(1),
						cost: z.enum(['무료', '일부 유료', '유료']),
						topics: z
							.array(z.enum(['기초 이론', 'LLM', '프롬프트', '코딩·실습', '수학', '공부', '업무', '안전·윤리']))
							.default([]),
					})
					.optional(),
			}),
		}),
	}),
};
