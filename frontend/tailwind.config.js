/** @type {import('tailwindcss').Config} */
export default {
	content: ['./src/**/*.{html,js,svelte,ts}'],
	theme: {
		extend: {
			colors: {
				primary: '#0397AB',
				secondary: '#C89B3C',
				dark: '#010A13',
				'dark-light': '#1E2328',
			}
		}
	},
	plugins: []
};
