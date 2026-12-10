/*
  fichier JavaScript qui permettra les interactions avec le navigateur
*/


// acces a son paquet de carte quand un nouveau tour est lancé
document.getElementById('paquet').addEventListener('click', () => { //on récupère l'id auquel on doit ajouter une route flask
  fetch('/nv_main', {method: 'POST'}) // nv_main est le nom qu'on donne a la route, POST signifie qu'on envoie une demande
  .then(response => response.json()) // on attend la réponse en json (traduction du python que js peut comprendre)
  .then(data => {
    console.log("Voici le paquet:", data.donnees); // simple test optionnel pour savoir ce qu'il se passe dans la console
    document.getElementById('affichage').innerText = 'paquet: ' + data.donnees; // on affiche les cartes dans un emplacement donné par le HTML (aucun asset pour l'instant, seulement du texte)
  })
  .catch(error => { // si jamais il y a une erreur dans la communication, on empêche le code de tout faire planter
    console.error('erreur de communication :', error);
  });
});

function deplacement(bloc_jeu){ // fonction pour naviguer entre les blocs de jeu
  document.querySelectorAll('.bloc_jeu').forEach(bloc => {
    bloc.style.display = 'none';
  });
  document.getElementById(bloc_jeu).style.display = 'block';
};

document.querySelectorAll('.btn_deplacement').forEach(button => {
  button.addEventListener('click', () => {
    let cible = button.getAttribute('data-nav')
    deplacement(cible);
  });
});

deplacement('menu')