var modal = document.getElementById("avatarModal");
        var btn = document.getElementById("chooseAvatarBtn");
        var span = document.getElementsByClassName("close")[0];

        btn.onclick = function() {
          modal.style.display = "block";
        }

        span.onclick = function() {
          modal.style.display = "none";
        }

        window.onclick = function(event) {
          if (event.target == modal) {
            modal.style.display = "none";
          }
        }

function selectAvatar(imageUrl, avatarId) {
const csrftoken = getCookie('csrftoken');
            
const data = {
    avatar_id: avatarId
};

fetch(updateAvatarUrl, {
method: 'POST',
headers: {
    'Content-Type': 'application/json',
    'X-CSRFToken': csrftoken,
},
    body: JSON.stringify(data),
    })
.then(response => response.json())
.then(data => {
    if (data.success) {
        document.querySelector('.left img').src = imageUrl;
        modal.style.display = "none";
    } else {
        console.error('Error al actualizar el avatar.');
    }
        })
        .catch((error) => {
            console.error('Error:', error);
        });
    }

function getCookie(name) {
    let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let cookie of cookies) {
                cookie = cookie.trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }