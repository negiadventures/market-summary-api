module.exports = {
  theme: {
    extend: {
      typography: ({ theme }) => ({
        invert: {
          css: {
            'thead th': {
              backgroundColor: theme('colors.gray.800'),
              color: theme('colors.white'),
            },
            'tbody td': {
              backgroundColor: theme('colors.gray.900'),
              borderColor: theme('colors.gray.700'),
            },
            a: {
              color: theme('colors.blue.400'),
              '&:hover': {
                color: theme('colors.blue.300'),
              },
            },
          },
        },
      }),
    },
  },
  plugins: [require('@tailwindcss/typography')],
};