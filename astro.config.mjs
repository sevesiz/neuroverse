// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import { bookSidebar } from './src/sidebar.generated.mjs';

const REPO = 'https://github.com/sevesiz/neuroverse';

export default defineConfig({
	site: 'https://neuroverse.fyi',
	markdown: {
		remarkPlugins: [remarkMath],
		rehypePlugins: [rehypeKatex],
	},
	integrations: [
		starlight({
			title: 'NEUROVERSE',
			description: '누구나 무료로 읽고, 누구나 고칠 수 있는 한국어 AI 교재',
			defaultLocale: 'root',
			locales: {
				root: { label: '한국어', lang: 'ko' },
			},
			logo: { light: './src/assets/nv-mark-light.svg', dark: './src/assets/nv-mark-dark.svg', alt: '' },
			favicon: '/favicon.svg',
			social: [{ icon: 'github', label: 'GitHub', href: REPO }],
			editLink: { baseUrl: `${REPO}/edit/main/` },
			lastUpdated: true,
			customCss: ['katex/dist/katex.min.css', './src/styles/custom.css'],
			components: {
				Hero: './src/components/Hero.astro',
				PageTitle: './src/components/PageTitle.astro',
			},
			sidebar: [
				...bookSidebar,
				{
					// 활용 가이드: 글이 있는 폴더만 그룹으로 추가하세요 (빈 메뉴를 만들지 않기 위해).
					label: '활용 가이드',
					items: [
						{ label: '이 가이드에 대해', slug: 'guide' },
						{ label: '0 · 이 가이드를 읽는 법', collapsed: true, items: [{ autogenerate: { directory: 'guide/start' } }] },
						{ label: '1 · 도구 고르기', collapsed: true, items: [{ autogenerate: { directory: 'guide/tools' } }] },
						{ label: '2 · 잘 시키는 법', collapsed: true, items: [{ autogenerate: { directory: 'guide/prompting' } }] },
						{ label: '3 · 결과 다루기', collapsed: true, items: [{ autogenerate: { directory: 'guide/results' } }] },
						{ label: '4 · 상황별로 쓰기', collapsed: true, items: [{ autogenerate: { directory: 'guide/situations' } }] },
						{ label: '5 · 기능 제대로 쓰기', collapsed: true, items: [{ autogenerate: { directory: 'guide/features' } }] },
						{ label: '6 · 꿀팁과 사기 걸러내기', collapsed: true, items: [{ autogenerate: { directory: 'guide/tips' } }] },
					],
				},
				{
					label: '자료실',
					collapsed: true,
					items: [{ label: '자료실 안내', slug: 'library' }, { autogenerate: { directory: 'library' } }],
				},
				{
					label: '프로젝트',
					items: [
						{ label: '프로젝트 소개', slug: 'about' },
						{ label: '기여 안내', slug: 'contribute' },
					],
				},
			],
		}),
	],
});
