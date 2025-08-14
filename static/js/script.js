function searchDonor() {
    const query = document.getElementById('search_donor').value;
    const searchResults = document.getElementById('search-results');

    if (query.length < 2) {
        searchResults.innerHTML = '';
        return;
    }

    fetch(`/search_donors?q=${query}`)
        .then(response => response.json())
        .then(data => {
            searchResults.innerHTML = '';
            data.forEach(donor => {
                const div = document.createElement('div');
                div.innerHTML = `${donor.name} (ID: ${donor.id})`;
                div.onclick = () => selectDonor(donor.id, donor.name);
                searchResults.appendChild(div);
            });
        });
}

function selectDonor(id, name) {
    document.getElementById('donor_id').value = id;
    document.getElementById('donor_name').value = name;
    document.getElementById('search-results').innerHTML = '';
}
