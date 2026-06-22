document.addEventListener('DOMContentLoaded', () => {
    // 1. Animated Typing Effect
    const typingElement = document.getElementById('typing-text');
    if (typingElement) {
        const phrases = [
            'AI Automation Engineer',
            'Django Backend Developer',
            'E-commerce Automation Specialist'
        ];
        let phraseIndex = 0;
        let charIndex = 0;
        let currentPhrase = '';
        let isDeleting = false;
        let delay = 150;

        function type() {
            currentPhrase = phrases[phraseIndex];
            if (isDeleting) {
                typingElement.textContent = currentPhrase.substring(0, charIndex - 1);
                charIndex--;
                delay = 50;
            } else {
                typingElement.textContent = currentPhrase.substring(0, charIndex + 1);
                charIndex++;
                delay = 100;
            }

            if (!isDeleting && charIndex === currentPhrase.length) {
                isDeleting = true;
                delay = 2000; // Pause at full phrase
            } else if (isDeleting && charIndex === 0) {
                isDeleting = false;
                phraseIndex = (phraseIndex + 1) % phrases.length;
                delay = 500; // Pause before next phrase
            }

            setTimeout(type, delay);
        }
        
        // Start typing
        type();
    }

    // 2. Contact Form AJAX Submission
    const contactForm = document.getElementById('contact-form');
    const contactResponse = document.getElementById('contact-response');

    if (contactForm) {
        contactForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(contactForm);
            
            // Show loading state
            const submitBtn = contactForm.querySelector('button[type="submit"]');
            const originalText = submitBtn.innerHTML;
            submitBtn.disabled = true;
            submitBtn.innerHTML = `
                <svg class="animate-spin -ml-1 mr-3 h-5 w-5 text-white inline-block" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                    <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg> Sending...`;

            try {
                const response = await fetch(contactForm.action, {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest',
                        'X-CSRFToken': formData.get('csrfmiddlewaretoken')
                    }
                });

                const data = await response.json();
                
                if (data.status === 'success') {
                    contactResponse.className = "mt-4 p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-sm";
                    contactResponse.innerHTML = data.message;
                    contactResponse.classList.remove('hidden');
                    contactForm.reset();
                } else {
                    contactResponse.className = "mt-4 p-4 rounded-xl bg-red-500/10 border border-red-500/20 text-red-400 text-sm";
                    contactResponse.innerHTML = "Submission failed. Please check details and try again.";
                    contactResponse.classList.remove('hidden');
                }
            } catch (err) {
                contactResponse.className = "mt-4 p-4 rounded-xl bg-red-500/10 border border-red-500/20 text-red-400 text-sm";
                contactResponse.innerHTML = "An unexpected error occurred. Please try again later.";
                contactResponse.classList.remove('hidden');
            } finally {
                submitBtn.disabled = false;
                submitBtn.innerHTML = originalText;
            }
        });
    }

    // 3. Appointment Booking AJAX Submission
    const bookingForm = document.getElementById('booking-form');
    const bookingResponse = document.getElementById('booking-response');

    if (bookingForm) {
        bookingForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(bookingForm);
            
            const submitBtn = bookingForm.querySelector('button[type="submit"]');
            const originalText = submitBtn.innerHTML;
            submitBtn.disabled = true;
            submitBtn.innerHTML = `
                <svg class="animate-spin -ml-1 mr-3 h-5 w-5 text-white inline-block" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                    <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg> Requesting Slot...`;

            try {
                const response = await fetch(bookingForm.action, {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest',
                        'X-CSRFToken': formData.get('csrfmiddlewaretoken')
                    }
                });

                const data = await response.json();

                if (data.status === 'success') {
                    bookingResponse.className = "mt-4 p-4 rounded-xl bg-emerald-500/10 border border-emerald-500/20 text-emerald-400 text-sm";
                    bookingResponse.innerHTML = data.message;
                    bookingResponse.classList.remove('hidden');
                    bookingForm.reset();
                } else {
                    let errMsg = "Please correct the following errors:<br>";
                    if (data.errors) {
                        for (let key in data.errors) {
                            errMsg += `• ${key}: ${data.errors[key].join(', ')}<br>`;
                        }
                    } else {
                        errMsg = "Booking submission failed. Please try another time slot.";
                    }
                    bookingResponse.className = "mt-4 p-4 rounded-xl bg-red-500/10 border border-red-500/20 text-red-400 text-sm";
                    bookingResponse.innerHTML = errMsg;
                    bookingResponse.classList.remove('hidden');
                }
            } catch (err) {
                bookingResponse.className = "mt-4 p-4 rounded-xl bg-red-500/10 border border-red-500/20 text-red-400 text-sm";
                bookingResponse.innerHTML = "An unexpected error occurred. Please try again later.";
                bookingResponse.classList.remove('hidden');
            } finally {
                submitBtn.disabled = false;
                submitBtn.innerHTML = originalText;
            }
        });
    }
});
