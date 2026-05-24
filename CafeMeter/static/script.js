document.querySelectorAll('.vote-btn').forEach(button => {

    button.addEventListener('click', async () => {

        const coffeeId = button.dataset.id;

        try {

            const response = await fetch(`/vote/${coffeeId}`, {
                method: 'POST'
            });

            const data = await response.json();

            if (data.success) {

                document.getElementById(`votes-${coffeeId}`).innerHTML =
                    `☕ ${data.votes} Votes`;

            }

        } catch (error) {

            console.log(error);
            alert('Something went wrong');

        }

    });

});