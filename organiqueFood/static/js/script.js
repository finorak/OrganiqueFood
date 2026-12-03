document.querySelectorAll('.product').forEach(product => {
    product.addEventListener('mouseenter', () => {
        const choices = product.querySelector('.choices')
        if (choices) {
            choices.classList.add('active')
        }
    })

    product.addEventListener('mouseleave', () => {
        const choices = product.querySelector('.choices')
        if (choices) {
            choices.classList.remove('active')
        }
    })
})