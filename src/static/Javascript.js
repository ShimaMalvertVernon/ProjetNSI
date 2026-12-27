/*
  fichier JavaScript qui permettra les interactions avec le navigateur
*/

let affichage = document.getElementById('affichage');

// acces a son paquet de carte quand un nouveau tour est lancé
document.getElementById('paquet').addEventListener('click', () => { //on récupère l'id auquel on doit ajouter une route flask
  boutonPaquet.disabled = true; // le bouton ne peut plus être utilisé après le début de la partie
  fetch('/nv_main', {method: 'POST'}) // nv_main est le nom qu'on donne a la route, POST signifie qu'on envoie une demande
  .then(response => response.json()) // on attend la réponse en json (traduction du python que js peut comprendre)
  .then(data => { // quand on a obtenu la réponse, on l'utilise
    affichage.innerHTML = ''; // on efface l'ancien contenu du bloc affichage
    data.donnees.forEach((carte) => { // pour chaque valeur du dictionnaire on donne la fonction suivante
      let btn = document.createElement('button'); // on crée un bouton
      btn.type = 'button'; // on donne un type bouton au bouton
      btn.className = 'btn_carte'; // on donne une classe au bouton
      document.getElementById('plateau').innerHTML = '';
      // btn.textContent = carte.nom; // on donne un nom au bouton // déso je la retire pour l'instant
      
      btn.dataset.identifiant = carte.identifiant; // on attribut un entier à chaque bouton pour le récupérer plus facilement

      let img = document.createElement('img');
      img.src = '/static/cartes/' + carte.identifiant + '.png'
      btn.appendChild(img)

      affichage.appendChild(btn); // on range le bouton dans le bloc affichage
    });

  })
  .catch(error => { // si jamais il y a une erreur dans la communication, on empêche le code de tout faire planter
    console.error('erreur de communication :', error);
    document.getElementById('paquet').disabled = false;
  });
});

// dynamisme des cartes pour pouvoir les jouer dans les plis
affichage.addEventListener('click', (event) => {
  let btn = event.target.closest('.btn_carte'); // avec cette syntaxe, on récupère le bouton cliqué car il est attribué au bloc affichage
  if (!btn) return; // un click hors d'un bouton ne lance pas de requête fetch
  let numCarte = Number(btn.dataset.identifiant); // on récupère le numéro attribué au bouton pour reconnaitre la carte en python

  fetch('/carte_a_jouer', {  // on renvoie une requête
    method: 'POST',
    headers: { 'Content-Type': 'application/json' }, // annonce au flask que le contenu de la requête est en json, on ne pourrait pas récupérer ce contenu dans le flask sans ça
    body: JSON.stringify({ identifiant: numCarte }) // on envoie un paramêtre pour les fonctions python
  })
  .then(response => response.json())
  .then(data => {
    console.log(data)
    if (!data.valide) return; // si le coup n'est pas valide, on ne fais rien
    let plateau = document.getElementById('plateau')
    plateau.appendChild(btn);
  })
  .catch(error => {
    console.log('erreur de communication :', error);
  });
});

function deplacement(bloc_jeu){ // fonction pour naviguer entre les blocs de jeu
  document.querySelectorAll('.bloc_jeu').forEach(bloc => {
    bloc.style.display = 'none';
  });
  document.getElementById(bloc_jeu).style.display = 'flex';
};

document.querySelectorAll('.btn_deplacement').forEach(button => {
  button.addEventListener('click', () => {
    let cible = button.getAttribute('data-nav')
    deplacement(cible);
  });
});

deplacement('menu')