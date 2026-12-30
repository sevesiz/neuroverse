// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightSidebarTopics from 'starlight-sidebar-topics';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';
import { bookSidebar } from './src/sidebar.generated.mjs';

const REPO = 'https://github.com/sevesiz/neuroverse';

// 활용 가이드: 글이 있는 폴더만 그룹으로 추가하세요 (빈 메뉴를 만들지 않기 위해).
const guideSidebar = [
	{ label: '이 가이드에 대해', slug: 'guide' },
	{ label: '0 · 이 가이드를 읽는 법', collapsed: true, items: [{ autogenerate: { directory: 'guide/start' } }] },
	{ label: '1 · 도구 고르기', collapsed: true, items: [{ autogenerate: { directory: 'guide/tools' } }] },
	{ label: '2 · 잘 시키는 법', collapsed: true, items: [{ autogenerate: { directory: 'guide/prompting' } }] },
	{ label: '3 · 결과 다루기', collapsed: true, items: [{ autogenerate: { directory: 'guide/results' } }] },
	{ label: '4 · 상황별로 쓰기', collapsed: true, items: [{ autogenerate: { directory: 'guide/situations' } }] },
	{ label: '5 · 기능 제대로 쓰기', collapsed: true, items: [{ autogenerate: { directory: 'guide/features' } }] },
	{ label: '6 · 꿀팁과 사기 걸러내기', collapsed: true, items: [{ autogenerate: { directory: 'guide/tips' } }] },
	{ label: '7 · 에이전트 도구 이해하기', collapsed: true, items: [{ autogenerate: { directory: 'guide/agents' } }] },
];

// 자료실: 첫 페이지가 걸러 보기 목록이고, 아래는 전체 자료를 접어 둔 목록입니다.
const librarySidebar = [
	{ label: '자료실 · 찾아보기', slug: 'library' },
	{ label: '모든 자료', collapsed: true, items: [{ autogenerate: { directory: 'library' } }] },
];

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
				Search: './src/components/HeaderTopics.astro',
				Sidebar: './src/components/Sidebar.astro',
			},
			plugins: [
				// 위쪽 탭(1권 · 2권 · 활용 가이드 · 자료실). 왼쪽 메뉴에는 지금 보고 있는 영역의 목차만 나옵니다.
				starlightSidebarTopics(
					[
						{ id: 'clear', label: '1권 · AI 바로 알기', link: '/clear/', items: bookSidebar[0].items },
						{ id: 'basics', label: '2권 · 기초 이론', link: '/basics/', items: bookSidebar[1].items },
						{ id: 'guide', label: '활용 가이드', link: '/guide/', items: guideSidebar },
						{ id: 'library', label: '자료실', link: '/library/', items: librarySidebar },
						{
							id: 'project',
							label: '프로젝트',
							link: '/about/',
							items: [
								{ label: '프로젝트 소개', slug: 'about' },
								{ label: '기여 안내', slug: 'contribute' },
							],
						},
					],
				),
			],
		}),
	],
});
