// ======================================
// LINKSHORT - JAVASCRIPT
// ======================================


// 1. COPY SHORT URL

function copyShortLink(button) {

    const link = document.querySelector(".result-link-row a");

    if (!link) return;

    navigator.clipboard.writeText(link.href)
        .then(function () {

            button.textContent = "Copied!";

            const feedback = document.querySelector(".copy-feedback");

            if (feedback) {
                feedback.textContent = "Short link copied successfully!";
            }

            setTimeout(function () {
                button.textContent = "Copy";
            }, 1800);

        })
        .catch(function () {

            const feedback = document.querySelector(".copy-feedback");

            if (feedback) {
                feedback.textContent = "Copy failed. Please copy manually.";
            }

        });
}


// 2. GENERATE QR CODE

document.addEventListener("DOMContentLoaded", function () {

    const qrContainer = document.getElementById("qrcode");

    if (!qrContainer) return;

    const shortLinkElement = document.querySelector(".result-link-row a");

    if (!shortLinkElement) return;

    const shortLink = shortLinkElement.href;

    if (typeof QRCode !== "undefined") {

        new QRCode(qrContainer, {
            text: shortLink,
            width: 180,
            height: 180,
            colorDark: "#29213f",
            colorLight: "#ffffff",
            correctLevel: QRCode.CorrectLevel.H
        });

    } else {
        qrContainer.textContent = "QR code could not load.";
    }

});


// 3. DOWNLOAD QR CODE

function downloadQR() {

    const qrContainer = document.getElementById("qrcode");

    if (!qrContainer) return;

    const canvas = qrContainer.querySelector("canvas");
    const image = qrContainer.querySelector("img");

    let imageURL = "";

    if (canvas) {
        imageURL = canvas.toDataURL("image/png");
    } else if (image && image.src) {
        imageURL = image.src;
    }

    if (!imageURL) {
        alert("QR Code is not ready yet. Please wait.");
        return;
    }

    const link = document.createElement("a");

    link.href = imageURL;
    link.download = "LinkShort-QR-Code.png";

    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);

}