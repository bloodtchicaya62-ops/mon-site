// Simple form handling
document.querySelector('form').addEventListener('submit', function(e) {
    e.preventDefault();
    alert('Merci pour votre message ! Nous vous contacterons bientôt.');
});

// Modal overlay and content - create once on page load
const logoModal = document.createElement('div');
logoModal.style.position = 'fixed';
logoModal.style.top = '0';
logoModal.style.left = '0';
logoModal.style.width = '100%';
logoModal.style.height = '100%';
logoModal.style.backgroundColor = 'rgba(0, 0, 0, 0.7)';
logoModal.style.display = 'none';
logoModal.style.alignItems = 'center';
logoModal.style.justifyContent = 'center';
logoModal.style.zIndex = '9999';

const logoModalContent = document.createElement('div');
logoModalContent.style.backgroundColor = 'white';
logoModalContent.style.padding = '20px';
logoModalContent.style.borderRadius = '10px';
logoModalContent.style.display = 'flex';
logoModalContent.style.alignItems = 'center';
logoModalContent.style.justifyContent = 'center';
logoModalContent.style.width = '300px';
logoModalContent.style.height = '300px';
logoModalContent.style.transition = 'opacity 0.3s ease';
logoModalContent.style.opacity = '0';
logoModalContent.style.boxShadow = '0 20px 60px rgba(0, 0, 0, 0.5)';

const logoModalImage = document.createElement('img');
logoModalImage.style.maxWidth = '100%';
logoModalImage.style.maxHeight = '100%';
logoModalImage.style.border = '2px solid #4f7cf7';
logoModalImage.style.borderRadius = '5px';

logoModalContent.appendChild(logoModalImage);
logoModal.appendChild(logoModalContent);
document.body.appendChild(logoModal);

// Close when clicking on the background
logoModal.addEventListener('click', function(e) {
    if (e.target === logoModal) {
        closeLogoModal();
    }
});

// Function to show image in a modal
function showImage(imagePath) {
    console.log('showImage function called');

    // Update image source
    logoModalImage.src = imagePath;

    // Show modal
    logoModal.style.display = 'flex';

    // Force reflow
    logoModal.offsetHeight;

    // Get logo position
    const logoLink = document.querySelector('.logo a');
    console.log('logoLink found:', !!logoLink);

    if (logoLink && logoLink.offsetParent !== null) {
        const logoRect = logoLink.getBoundingClientRect();
        const modalRect = logoModalContent.getBoundingClientRect();

        console.log('Logo rect:', logoRect);

        // Position modal to the right of the logo
        logoModalContent.style.left = (logoRect.left + logoRect.width + 10) + 'px';
        logoModalContent.style.top = (logoRect.top + logoRect.height / 2 - modalRect.height / 2) + 'px';
        logoModalContent.style.transform = 'none';

        console.log('Modal positioned at left:', logoModalContent.style.left, 'top:', logoModalContent.style.top);

        // Set the fade in after a brief moment
        setTimeout(() => {
            logoModalContent.style.opacity = '1';
        }, 10);
    } else {
        // Fallback to center
        console.log('Using fallback to center');
        logoModalContent.style.left = 'calc(50% + 20px)';
        logoModalContent.style.transform = 'translateX(-50%)';
        logoModalContent.style.opacity = '1';
    }
}

// Function to close the modal
function closeLogoModal() {
    logoModalContent.style.opacity = '0';
    setTimeout(() => {
        logoModal.style.display = 'none';
    }, 300);
}
