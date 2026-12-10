document.getElementById("reviewForm").addEventListener("submit", function(event) {
    event.preventDefault();

    const review = document.getElementById("review").value;

    const p = document.createElement("p");
    p.textContent = review;

    document.getElementById("reviews").appendChild(p);

    this.reset();
});