const codeInputs = document.querySelectorAll('.code-input input');
        const djangoInput = document.getElementById('id_code');

        codeInputs.forEach((input, index) => {
            input.addEventListener('input', (e) => {
                if (e.target.value && index < codeInputs.length - 1) {
                    codeInputs[index + 1].focus();
                }
                updateDjangoInput();
            });
            input.addEventListener('keydown', (e) => {
                if (e.key === 'Backspace' && !e.target.value && index > 0) {
                    codeInputs[index - 1].focus();
                }
            });
        });

        function updateDjangoInput() {
            djangoInput.value = Array.from(codeInputs).map(input => input.value).join('');
        }