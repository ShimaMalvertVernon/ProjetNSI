/*
  fichier JavaScript qui permettra les interactions avec le navigateur
*/

let Cartes = [
    {nom : "1 de Coeur",couleur : "Coeur", points : 0.5, poids : 1, id : "Coeur1"},
    {nom : "2 de Coeur", couleur : "Coeur", points : 0.5, poids : 2, id : "Coeur2"},
    {nom : "3 de Coeur", couleur : "Coeur", points : 0.5, poids : 3, id : "Coeur3"},
    {nom : "4 de Coeur", couleur : "Coeur", points : 0.5, poids : 4, id : "Coeur4"},
    {nom : "5 de Coeur", couleur : "Coeur", points : 0.5, poids : 5, id : "Coeur5"},
    {nom : "6 de Coeur", couleur : "Coeur", points : 0.5, poids : 6, id : "Coeur6"},
    {nom : "7 de Coeur", couleur : "Coeur", points : 0.5, poids : 7, id : "Coeur7"},
    {nom : "8 de Coeur", couleur : "Coeur", points : 0.5, poids : 8, id : "Coeur8"},
    {nom : "9 de Coeur", couleur : "Coeur", points : 0.5, poids : 9, id : "Coeur9"},
    {nom : "10 de Coeur", couleur : "Coeur", points : 0.5, poids : 10, id : "Coeur10"},
    {nom : "Valet de Coeur", couleur : "Coeur", points : 1.5, poids : 11, id : "CoeurValet"},
    {nom : "Cavalier de Coeur", couleur : "Coeur", points : 2.5, poids : 12, id : "CoeurCavalier"},
    {nom : "Dame de Coeur", couleur : "Coeur", points : 3.5, poids : 13, id : "CoeurDame"},
    {nom : "Roi de Coeur", couleur : "Coeur", points : 4.5, poids : 14, id : "CoeurRoi"},
    {nom : "1 de Carreau", couleur : "Carreau", points : 0.5, poids : 1, id : "Carreau1"},
    {nom : "2 de Carreau", couleur : "Carreau", points : 0.5, poids : 2, id : "Carreau2"},
    {nom : "3 de Carreau", couleur : "Carreau", points : 0.5, poids : 3, id : "Carreau3"},
    {nom : "4 de Carreau", couleur : "Carreau", points : 0.5, poids : 4, id : "Carreau4"},
    {nom : "5 de Carreau", couleur : "Carreau", points : 0.5, poids : 5, id : "Carreau5"},
    {nom : "6 de Carreau", couleur : "Carreau", points : 0.5, poids : 6, id : "Carreau6"},
    {nom : "7 de Carreau", couleur : "Carreau", points : 0.5, poids : 7, id : "Carreau7"},
    {nom : "8 de Carreau", couleur : "Carreau", points : 0.5, poids : 8, id : "Carreau8"},
    {nom : "9 de Carreau", couleur : "Carreau", points : 0.5, poids : 9, id : "Carreau9"},
    {nom : "10 de Carreau", couleur : "Carreau", points : 0.5, poids : 10, id : "Carreau10"},
    {nom : "Valet de Carreau", couleur : "Carreau", points : 1.5, poids : 11, id : "CarreauValet"},
    {nom : "Cavalier de Carreau", couleur : "Carreau", points : 2.5, poids : 12, id : "CarreauCavalier"},
    {nom : "Dame de Carreau", couleur : "Carreau", points : 3.5, poids : 13, id : "CarreauDame"},
    {nom : "Roi de Carreau", couleur : "Carreau", points : 4.5, poids : 14, id : "CarreauRoi"},
    {nom : "1 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 1, id : "Trèfle1"},
    {nom : "2 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 2, id : "Trèfle2"},
    {nom : "3 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 3, id : "Trèfle3"},
    {nom : "4 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 4, id : "Trèfle4"},
    {nom : "5 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 5, id : "Trèfle5"},
    {nom : "6 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 6, id : "Trèfle6"},
    {nom : "7 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 7, id : "Trèfle7"},
    {nom : "8 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 8, id : "Trèfle8"},
    {nom : "9 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 9, id : "Trèfle9"},
    {nom : "10 de Trèfle", couleur : "Trèfle", points : 0.5, poids : 10, id : "Trèfle10"},
    {nom : "Valet de Trèfle", couleur : "Trèfle", points : 1.5, poids : 11, id : "TrèfleValet"},
    {nom : "Cavalier de Trèfle", couleur : "Trèfle", points : 2.5, poids : 12, id : "TrèfleCavalier"},
    {nom : "Dame de Trèfle", couleur : "Trèfle", points : 3.5, poids : 13, id : "TrèfleDame"},
    {nom : "Roi de Trèfle", couleur : "Trèfle", points : 4.5, poids : 14, id : "TrèfleRoi"},
    {nom : "1 de Pique", couleur : "Pique", points : 0.5, poids : 1, id : "Pique1"},
    {nom : "2 de Pique", couleur : "Pique", points : 0.5, poids : 2, id : "Pique2"},
    {nom : "3 de Pique", couleur : "Pique", points : 0.5, poids : 3, id : "Pique3"},
    {nom : "4 de Pique", couleur : "Pique", points : 0.5, poids : 4, id : "Pique4"},
    {nom : "5 de Pique", couleur : "Pique", points : 0.5, poids : 5, id : "Pique5"},
    {nom : "6 de Pique", couleur : "Pique", points : 0.5, poids : 6, id : "Pique6"},
    {nom : "7 de Pique", couleur : "Pique", points : 0.5, poids : 7, id : "Pique7"},
    {nom : "8 de Pique", couleur : "Pique", points : 0.5, poids : 8, id : "Pique8"},
    {nom : "9 de Pique", couleur : "Pique", points : 0.5, poids : 9, id : "Pique9"},
    {nom : "10 de Pique", couleur : "Pique", points : 0.5, poids : 10, id : "Pique10"},
    {nom : "Valet de Pique", couleur : "Pique", points : 1.5, poids : 11, id : "PiqueValet"},
    {nom : "Cavalier de Pique", couleur : "Pique", points : 2.5, poids : 12, id : "PiqueCavalier"},
    {nom : "Dame de Pique", couleur : "Pique", points : 3.5, poids : 13, id : "PiqueDame"},
    {nom : "Roi de Pique", couleur : "Pique", points : 4.5, poids : 14, id : "PiqueRoi"},
    {nom : "1 d'Atout", couleur : "Atout", points : 4.5, poids : 101, id : "Atout1"},
    {nom : "2 d'Atout", couleur : "Atout", points : 0.5, poids : 102, id : "Atout2"},
    {nom : "3 d'Atout", couleur : "Atout", points : 0.5, poids : 103, id : "Atout3"},
    {nom : "4 d'Atout", couleur : "Atout", points : 0.5, poids : 104, id : "Atout4"},
    {nom : "5 d'Atout", couleur : "Atout", points : 0.5, poids : 105, id : "Atout5"},
    {nom : "6 d'Atout", couleur : "Atout", points : 0.5, poids : 106, id : "Atout6"},
    {nom : "7 d'Atout", couleur : "Atout", points : 0.5, poids : 107, id : "Atout7"},
    {nom : "8 d'Atout", couleur : "Atout", points : 0.5, poids : 108, id : "Atout8"},
    {nom : "9 d'Atout", couleur : "Atout", points : 0.5, poids : 109, id : "Atout9"},
    {nom : "10 d'Atout", couleur : "Atout", points : 0.5, poids : 110, id : "Atout10"},
    {nom : "11 d'Atout", couleur : "Atout", points : 0.5, poids : 111, id : "Atout11"},
    {nom : "12 d'Atout", couleur : "Atout", points : 0.5, poids : 112, id : "Atout12"},
    {nom : "13 d'Atout", couleur : "Atout", points : 0.5, poids : 113 , id : "Atout13"},
    {nom : "14 d'Atout", couleur : "Atout", points : 0.5, poids : 114, id : "Atout14"},
    {nom : "15 d'Atout", couleur : "Atout", points : 0.5, poids : 115, id : "Atout15"},
    {nom : "16 d'Atout", couleur : "Atout", points : 0.5, poids : 116, id : "Atout16"},
    {nom : "17 d'Atout", couleur : "Atout", points : 0.5, poids : 117, id : "Atout17"},
    {nom : "18 d'Atout", couleur : "Atout", points : 0.5, poids : 118, id : "Atout18"},
    {nom : "19 d'Atout", couleur : "Atout", points : 0.5, poids : 119, id : "Atout19"},
    {nom : "20 d'Atout", couleur : "Atout", points : 0.5, poids : 120, id : "Atout20"},
    {nom : "21 d'Atout", couleur : "Atout", points : 4.5, poids : 121, id : "Atout21"},
    {nom : "Excuse", couleur : "Excuse", points : 4.5, poids : 0, id : "Excuse"}

];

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

document.querySelectorAll('btn_deplacement').forEach(button => {
  button.addEventListener('click', () => {
    let cible = button.getAttribute('data-nav')
    deplacement(cible);
  });
});

deplacement('menu')