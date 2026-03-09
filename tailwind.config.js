module.exports = {
  content: ["./*.html"],
  theme: {
    extend: {
      colors: {
        carbon: {
          800: "#1a1a1a",
          900: "#111111",
          950: "#0a0a0a",
        },
        silver: {
          100: "#f4f4f5",
          400: "#a1a1aa",
          600: "#52525b",
        },
        accent: {
          white: "#ffffff",
          amber: "#f97316",
        },
      },
      fontFamily: {
        display: ["Barlow Condensed", "sans-serif"],
        body: ["Inter", "sans-serif"],
      },
    },
  },
  plugins: [],
};
