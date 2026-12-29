"""Métadonnées et questions fréquentes des pages générées par articles.py.

Chaque entrée de faq est (question, réponse texte pour Google, réponse HTML pour la page).
"""


def q(question, answer, answer_html=None):
    return (question, answer, answer_html or answer)


LYON_FAQ = [
    q('Où manger le meilleur flan de Lyon ?',
      "Parmi les adresses les plus citées : la pâtisserie Sébastien Bouillet à la Croix-Rousse, Alma par Marvin Brandao rue Bugeaud (Lyon 6e) et le Flanboyant, bar à flan de la rue Lanterne (Lyon 1er). Le classement de MeilleurFlan.fr permet de voir celles que les amateurs préfèrent."),
    q('Existe-t-il un concours du meilleur flan à Lyon ?',
      "Oui. Le Concours du meilleur flan pâtissier de France a lieu chaque printemps à Lyon depuis 2023, porté par le chef Fabrice Bonnot. L'édition 2026 s'est tenue place Bellecour les 18 et 19 avril : Julien Koren, chef pâtissier de Léon de Lyon, a gagné en flan traditionnel."),
    q('Combien coûte une part de flan à Lyon ?',
      "Le prix varie selon les adresses : une part de flan de boulangerie coûte généralement quelques euros, et un flan de chef un peu plus. Les prix renseignés par la communauté sont visibles dans le classement de MeilleurFlan.fr."),
]

MARSEILLE_FAQ = [
    q('Où manger le meilleur flan de Marseille ?',
      "Le premier concours du meilleur flan de Marseille, en octobre 2025, a classé Paéma (31 avenue Pasteur, 7e) premier, devant Graine de Vanille (94 boulevard Vauban, 6e) et Les Bonnes Graines (5 avenue de Hambourg, 8e). Gault&Millau recommande aussi Bricoleurs de Douceurs et Au Contraire."),
    q('Existe-t-il un concours du meilleur flan à Marseille ?',
      "Oui. La première édition s'est tenue le 11 octobre 2025 au Café du Fort, au fort Saint-Jean (Mucem), à l'initiative de Marseille en Bouche. Le jury comptait le chef Ludovic Turac et Benjamin Martinetto, de la Flanterie à Lyon."),
    q('Où goûter des flans de plusieurs parfums à Marseille ?',
      "Le Comptoir du Flan, enseigne montpelliéraine, propose une trentaine de parfums sur un stand éphémère aux Terrasses du Port (2e), ouvert le 31 octobre 2026 et prévu jusqu'en janvier 2027."),
]

PARIS_FAQ = [
    q('Où manger le meilleur flan de Paris ?',
      "Les guides citent souvent Utopie (11e), Kopain (10e), Mille & Un (6e) et La Goutte d'Or (18e). Le concours 2026 des boulangers du Grand Paris a, lui, classé Sweet Lab (Courbevoie) premier, et la Maison Delmontel (rue des Martyrs, 9e) première adresse parisienne."),
    q('Pourquoi parle-t-on de flan parisien ?',
      "« Flan parisien » est le surnom courant du flan pâtissier de boulangerie, sur pâte feuilletée ou brisée, que l'on trouve dans la plupart des boulangeries de la capitale."),
    q('Qui organise le concours du meilleur flan de Paris ?',
      "Le Syndicat des boulangers du Grand Paris organise un concours du meilleur flan pour les boulangeries d'Île-de-France. L'édition 2026, rebaptisée concours du meilleur flan du Grand Paris, s'est tenue le 9 juin 2026."),
]

TOULOUSE_FAQ = [
    q('Où manger le meilleur flan de Toulouse ?',
      "Parmi les adresses les plus citées : Georgette (62 avenue Antoine-de-Saint-Exupéry), dont le flan vanille a gagné le concours du meilleur flan de Haute-Garonne en 2024, Flan Flan, bar à flans du 60 rue des Tourneurs, et Sandyan, rue d'Alsace-Lorraine."),
    q('Existe-t-il un bar à flans à Toulouse ?',
      "Oui. Flan Flan, 60 rue des Tourneurs, a ouvert au printemps 2026. Autour d'un flan vanille, la carte propose des flans au praliné (pistache, cacahuète, noisette), un flan liégeois au café et des recettes éphémères."),
    q('Combien coûte un flan à Toulouse ?',
      "Cela dépend des adresses. Chez Flan Flan, Le Bonbon annonçait à l'ouverture des parts à partir de 5,50 € pour la vanille et 6,50 € pour les autres parfums. Les prix renseignés par la communauté sont visibles dans le classement de MeilleurFlan.fr.",
      "Cela dépend des adresses. Chez Flan Flan, Le Bonbon annonçait à l'ouverture des parts à partir de 5,50 € pour la vanille et 6,50 € pour les autres parfums. Les prix renseignés par la communauté sont visibles dans <a href=\"/?ville=Toulouse\">le classement de Toulouse</a>."),
]

RECETTE_FAQ = [
    q('Quelle pâte utiliser pour un flan pâtissier ?',
      "Une pâte feuilletée pur beurre donne un fond croustillant et feuilleté ; une pâte brisée donne un fond plus sablé et plus ferme. Les deux sont traditionnelles. L'essentiel est qu'elle soit bien froide avant la cuisson."),
    q('Maïzena ou poudre à flan ?',
      "Les deux fonctionnent. La fécule de maïs (Maïzena) est la plus courante. La poudre à flan contient de l'amidon, des arômes et parfois un colorant : elle donne une couleur plus jaune mais un goût moins naturel."),
    q('À quelle température cuire un flan pâtissier ?',
      "Autour de 180 °C, chaleur statique, sur la grille du bas du four, pendant 45 à 55 minutes pour un moule de 22 à 24 cm. Si la surface fissure, baissez à 170 °C et prolongez la cuisson."),
    q('Combien de temps laisser reposer un flan avant de le couper ?',
      "Au moins 4 heures au réfrigérateur, idéalement une nuit. Le flan finit de prendre en refroidissant : coupé tiède, il s'effondre."),
]

CONSERVATION_FAQ = [
    q('Combien de temps se conserve un flan pâtissier ?',
      "2 à 3 jours au réfrigérateur, bien couvert. Il est meilleur dans les 48 heures."),
    q('Peut-on laisser un flan hors du frigo ?',
      "Pas plus de deux heures environ, et moins quand il fait chaud. C'est un dessert à base de lait et d'œufs, qui doit rester au froid."),
    q('Peut-on congeler un flan pâtissier ?',
      "Oui, environ deux à trois mois, bien emballé. L'appareil peut rendre un peu d'eau et la pâte perd son croustillant. Décongelez-le au réfrigérateur et ne le recongelez pas."),
]

FAR_FAQ = [
    q('Quelle est la différence entre un flan et un far breton ?',
      "Le flan pâtissier a un fond de pâte et une crème épaissie à l'amidon. Le far breton n'a pas de pâte : c'est une pâte épaisse à base de farine, d'œufs et de lait, souvent garnie de pruneaux, cuite directement dans un plat."),
    q('Quelle est la différence entre un flan et un clafoutis ?',
      "Le clafoutis n'a pas de pâte : c'est un appareil léger à base d'œufs, de lait et d'un peu de farine, versé sur des fruits, traditionnellement des cerises. Le flan pâtissier repose sur une pâte et ne contient pas de fruits dans sa version classique."),
    q('Crème caramel et flan, est-ce la même chose ?',
      "Non. La crème caramel, ou flan aux œufs, ne contient que des œufs, du lait, du sucre et un caramel, et cuit au bain-marie. Le flan pâtissier contient de l'amidon et cuit sur une pâte."),
]

PATE_FAQ = [
    q('Faut-il cuire la pâte à blanc pour un flan pâtissier ?',
      "Ce n'est pas obligatoire, mais c'est la solution la plus sûre si votre four chauffe peu par le bas. Précuisez le fond 15 à 20 minutes sous du papier cuisson et des billes, puis versez l'appareil."),
    q('Sur quelle grille cuire un flan pâtissier ?',
      "Sur la grille la plus basse du four, voire directement sur la sole, en chaleur statique. Le fond reçoit ainsi la chaleur la plus directe et cuit en même temps que l'appareil."),
    q('Peut-on recuire un flan dont la pâte n\'est pas cuite ?',
      "Oui, s'il est encore chaud : remettez-le 10 à 15 minutes en bas du four, la surface protégée par du papier aluminium si elle colore trop. Froid, le rattrapage est plus incertain.",
      "Oui, s'il est encore chaud : remettez-le 10 à 15 minutes en bas du four, la surface protégée par du papier aluminium si elle colore trop. Froid, le rattrapage est plus incertain. Pour vérifier l'appareil, voyez <a href=\"/savoir-si-flan-cuit\">comment savoir si un flan est cuit</a>."),
]

LIQUIDE_FAQ = [
    q('Pourquoi mon flan pâtissier reste liquide ?',
      "Le plus souvent, la crème n'a pas assez bouilli sur le feu : l'amidon n'a pas fini d'épaissir et l'amylase des jaunes d'œuf peut le liquéfier. L'autre cause fréquente est un flan coupé avant 4 heures de repos au froid."),
    q('Combien de temps faire bouillir la crème d\'un flan ?',
      "Environ 1 minute 30 à ébullition franche, en fouettant sans arrêt, une fois que la crème a épaissi. C'est la durée retenue par l'INBP pour la crème pâtissière."),
    q('Peut-on recuire un flan trop liquide ?',
      "Oui, s'il est encore chaud : remettez-le en bas du four et vérifiez toutes les 5 minutes. Une fois refroidi, le rattrapage est difficile et risque de dessécher la pâte.",
      "Oui, s'il est encore chaud : remettez-le en bas du four et vérifiez toutes les 5 minutes. Une fois refroidi, le rattrapage est difficile et risque de dessécher la pâte. Pour repérer le bon moment, voyez <a href=\"/savoir-si-flan-cuit\">comment savoir si un flan est cuit</a>."),
]

SITE_FAQ = [
    q('Comment fonctionne le classement de MeilleurFlan.fr ?',
      "Le classement est participatif : chaque visiteur peut voter pour les flans qu'il a aimés. Dans chaque ville, les flans sont classés par nombre de votes. On peut aussi trier par distance ou par prix.",
      "Le classement est participatif : chaque visiteur peut voter pour les flans qu'il a aimés. Dans chaque ville, les flans sont classés par nombre de votes. On peut aussi trier par distance ou par prix. <a href=\"/\">Voir le classement</a>."),
    q('Comment ajouter un flan ?',
      "Cliquez sur « Ajouter un flan », cherchez la boulangerie par son nom ou son adresse, puis renseignez le prix, la texture et la pâte. Si le flan existe déjà, le site vous le propose pour voter plutôt que de créer un doublon."),
    q('Pourquoi mon flan n\'apparaît-il pas tout de suite ?',
      "Chaque nouveau flan est vérifié avant d'être publié, pour éviter les doublons, les erreurs d'adresse et les abus. La vérification est généralement faite rapidement."),
    q('Peut-on voter plusieurs fois ?',
      "Non : un vote par flan et par appareil. Vous pouvez retirer votre vote à tout moment en cliquant à nouveau sur le bouton."),
    q('Comment ajouter une photo de flan ?',
      "Depuis la fiche d'un flan, choisissez « Ajouter une photo ». Les photos sont vérifiées avant d'apparaître sur le site. Merci de n'envoyer que vos propres photos."),
    q('Que signifie « Repéré par » sur une fiche ?',
      "Ce badge indique qu'une adresse a été citée par un guide, un média ou un concours, avec un lien vers la source. Il ne remplace pas les votes : le classement reste fait par les visiteurs."),
    q('Une information est fausse ou la boulangerie a fermé, que faire ?',
      "Ouvrez la fiche du flan et choisissez « Signaler une erreur ». Le flan est retiré du classement le temps d'une vérification."),
    q('MeilleurFlan.fr est-il gratuit ?',
      "Oui, le site est gratuit, sans inscription. Aucune boulangerie ne paie pour apparaître ou être mieux classée."),
]

FLAN_FAQ = [
    q('Quelle est la différence entre flan et flan pâtissier ?',
      "Le flan pâtissier cuit sur une pâte et contient de l'amidon ; le flan aux œufs, ou crème caramel, n'a ni pâte ni amidon et cuit au bain-marie.",
      "Le flan pâtissier cuit sur une pâte et contient de l'amidon ; le flan aux œufs, ou crème caramel, n'a ni pâte ni amidon et cuit au bain-marie. <a href=\"/difference-flan-flan-patissier\">Tout comprendre</a>."),
    q('Comment reconnaître un bon flan pâtissier ?',
      "Un appareil lisse et crémeux, une pâte cuite jusqu'au fond, un vrai goût de vanille et une surface bien caramélisée.",
      "Un appareil lisse et crémeux, une pâte cuite jusqu'au fond, un vrai goût de vanille et une surface bien caramélisée. <a href=\"/guide-flan-patissier\">Les critères en détail</a>."),
    q('Comment savoir si un flan est cuit ?',
      "Les bords sont pris, le centre tremble encore légèrement et une lame plantée à mi-chemin entre le bord et le centre ressort presque propre.",
      "Les bords sont pris, le centre tremble encore légèrement et une lame plantée à mi-chemin entre le bord et le centre ressort presque propre. <a href=\"/savoir-si-flan-cuit\">Les 5 signes</a>."),
    q('Combien de temps se conserve un flan ?',
      "2 à 3 jours au réfrigérateur, bien couvert.",
      "2 à 3 jours au réfrigérateur, bien couvert. <a href=\"/conservation-flan\">Frigo et congélation</a>."),
]


def faq_section(title, items, anchor=''):
    rows = '\n'.join(f'    <details><summary>{qq}</summary><div><p>{ah}</p></div></details>' for qq, _, ah in items)
    a = f' id="{anchor}"' if anchor else ''
    return f'  <h2{a}>{title}</h2>\n  <div class="faq">\n{rows}\n  </div>'


GUIDES_LIST = """  <h2 id="guides">Tous les guides</h2>
  <ul>
    <li><a href="/meilleur-flan-lyon">Les meilleurs flans de Lyon</a></li>
    <li><a href="/meilleur-flan-paris">Les meilleurs flans de Paris</a></li>
    <li><a href="/meilleur-flan-marseille">Les meilleurs flans de Marseille</a></li>
    <li><a href="/meilleur-flan-toulouse">Les meilleurs flans de Toulouse</a></li>
    <li><a href="/recette-flan-patissier">Recette du flan pâtissier</a></li>
    <li><a href="/conservation-flan">Combien de temps se conserve un flan ?</a></li>
    <li><a href="/flan-far-clafoutis-difference">Flan, far breton, clafoutis, crème caramel : les différences</a></li>
    <li><a href="/savoir-si-flan-cuit">Comment savoir si un flan est cuit ?</a></li>
    <li><a href="/flan-pate-pas-cuite">Pâte du flan pas cuite en dessous : que faire ?</a></li>
    <li><a href="/flan-trop-liquide">Flan trop liquide ou qui ne prend pas : que faire ?</a></li>
    <li><a href="/difference-flan-flan-patissier">Flan ou flan pâtissier ?</a></li>
    <li><a href="/guide-flan-patissier">Reconnaître un bon flan pâtissier</a></li>
    <li><a href="/stickers">Stickers flan : In Flan We Trust et flan à paillettes</a></li>
  </ul>"""

RECIPE_LD = {
    '@type': 'Recipe',
    'name': 'Flan pâtissier',
    'description': 'La recette du flan pâtissier sur pâte feuilletée : crème vanille épaissie sur le feu, cuisson au four et repos au froid.',
    'recipeCategory': 'Dessert',
    'recipeCuisine': 'Française',
    'recipeYield': '8 parts',
    'prepTime': 'PT30M',
    'cookTime': 'PT50M',
    'totalTime': 'PT5H20M',
    'keywords': 'flan pâtissier, flan parisien, recette flan',
    'author': {'@type': 'Organization', 'name': 'MeilleurFlan.fr'},
    'recipeIngredient': [
        '1 pâte feuilletée pur beurre (environ 250 g)', '750 ml de lait entier', '250 ml de crème liquide entière',
        '4 œufs', '170 g de sucre', '90 g de fécule de maïs', '1 gousse de vanille'],
    'recipeInstructions': [
        {'@type': 'HowToStep', 'name': 'Foncer le moule', 'text': 'Foncer un moule de 22 à 24 cm avec la pâte, piquer le fond et réserver 30 minutes au réfrigérateur.'},
        {'@type': 'HowToStep', 'name': 'Infuser la vanille', 'text': 'Chauffer le lait et la crème avec la vanille fendue et grattée, laisser infuser 10 minutes.'},
        {'@type': 'HowToStep', 'name': "Préparer l'appareil", 'text': 'Fouetter les œufs et le sucre, ajouter la fécule, puis verser le lait chaud petit à petit en fouettant.'},
        {'@type': 'HowToStep', 'name': 'Épaissir sur le feu', 'text': "Cuire à feu moyen en fouettant sans arrêt jusqu'à épaississement, laisser bouillonner une minute."},
        {'@type': 'HowToStep', 'name': 'Cuire', 'text': 'Verser sur la pâte et cuire 45 à 55 minutes à 180 °C sur la grille du bas, jusqu\'à ce que la surface soit dorée et le centre encore tremblant.'},
        {'@type': 'HowToStep', 'name': 'Reposer', 'text': 'Laisser refroidir puis réfrigérer au moins 4 heures avant de couper.'},
    ],
}

SPECS = {
    'meilleur-flan-lyon': dict(
        slug='meilleur-flan-lyon',
        published='2026-12-03',
        title='Meilleur flan de Lyon : les adresses à connaître (2026)',
        description="Bouillet à la Croix-Rousse, Alma rue Bugeaud, le Flanboyant… Les meilleures adresses de flan pâtissier à Lyon, repérées par les guides et la presse.",
        headline='Où manger le meilleur flan pâtissier à Lyon ?',
        h1='Où manger le meilleur flan à Lyon ?',
        faq=LYON_FAQ,
    ),
    'meilleur-flan-paris': dict(
        slug='meilleur-flan-paris',
        published='2026-12-03',
        title='Meilleur flan de Paris : adresses et palmarès (2026)',
        description="Utopie, Kopain, Mille & Un et le palmarès des boulangers du Grand Paris : où manger le meilleur flan parisien.",
        headline='Où manger le meilleur flan à Paris ?',
        h1='Où manger le meilleur flan à Paris ?',
        faq=PARIS_FAQ,
    ),
    'meilleur-flan-marseille': dict(
        slug='meilleur-flan-marseille',
        title='Meilleur flan de Marseille : les adresses (2026)',
        description="Paéma (7e) a gagné le concours du meilleur flan de Marseille, devant Graine de Vanille et Les Bonnes Graines. Adresses, palmarès et bons plans.",
        headline='Où manger le meilleur flan à Marseille ?',
        h1='Où manger le meilleur flan à Marseille ?',
        published='2026-12-15',
        faq=MARSEILLE_FAQ,
    ),
    'meilleur-flan-toulouse': dict(
        slug='meilleur-flan-toulouse',
        title='Meilleur flan de Toulouse : les adresses (2026)',
        description="Georgette, lauréat du meilleur flan de Haute-Garonne, Flan Flan, bar à flans rue des Tourneurs, et Sandyan : où manger le meilleur flan à Toulouse.",
        headline='Où manger le meilleur flan à Toulouse ?',
        h1='Où manger le meilleur flan à Toulouse ?',
        published='2026-12-29',
        faq=TOULOUSE_FAQ,
    ),
    'recette-flan-patissier': dict(
        slug='recette-flan-patissier',
        published='2026-12-03',
        title='Recette du flan pâtissier : la méthode pas à pas',
        description="La recette du flan pâtissier maison : ingrédients, crème épaissie sur le feu, cuisson, repos et les erreurs à éviter pour un flan crémeux.",
        headline='Recette du flan pâtissier : la méthode pas à pas',
        h1='La recette du flan pâtissier',
        faq=RECETTE_FAQ,
        ld_extra=[RECIPE_LD],
    ),
    'conservation-flan': dict(
        slug='conservation-flan',
        published='2026-12-03',
        title='Combien de temps se conserve un flan pâtissier ?',
        description="Au réfrigérateur, hors du frigo ou au congélateur : combien de temps garder un flan pâtissier et comment le conserver sans abîmer sa texture.",
        headline='Combien de temps se conserve un flan pâtissier ?',
        h1='Combien de temps se conserve un flan ?',
        faq=CONSERVATION_FAQ,
    ),
    'flan-far-clafoutis-difference': dict(
        slug='flan-far-clafoutis-difference',
        published='2026-12-03',
        title='Flan, far, clafoutis, crème caramel : les différences',
        description="Pâte, farine, amidon, cuisson : ce qui distingue vraiment le flan pâtissier, le far breton, le clafoutis et la crème caramel.",
        headline='Flan, far breton, clafoutis, crème caramel : quelles différences ?',
        h1='Flan, far, clafoutis : quelles différences ?',
        faq=FAR_FAQ,
    ),
    'flan-pate-pas-cuite': dict(
        slug='flan-pate-pas-cuite',
        title='Pâte du flan pas cuite en dessous : que faire ?',
        description="Pâte molle sous le flan ? Cuisez-le sur la grille du bas, avec une pâte bien froide et une crème épaissie, ou précuisez le fond à blanc. Nos solutions.",
        headline='Pâte du flan pas cuite en dessous : causes et solutions',
        h1='Pâte du flan pas cuite en dessous : que faire ?',
        published='2026-12-08',
        faq=PATE_FAQ,
    ),
    'flan-trop-liquide': dict(
        slug='flan-trop-liquide',
        title='Flan trop liquide ou qui ne prend pas : que faire ?',
        description="Flan liquide ? La crème doit bouillir 1 min 30 sur le feu, avec 80 à 100 g de fécule par litre, puis reposer 4 h au froid. Causes et solutions.",
        headline='Flan trop liquide ou qui ne prend pas : causes et solutions',
        h1='Flan trop liquide ou qui ne prend pas : que faire ?',
        published='2026-12-22',
        faq=LIQUIDE_FAQ,
    ),
    'faq': dict(
        slug='faq',
        title='Questions fréquentes — MeilleurFlan.fr',
        description="Comment fonctionne le classement, comment ajouter un flan ou une photo, et toutes les questions sur le flan pâtissier.",
        headline='Questions fréquentes',
        h1='Questions fréquentes',
        meta_line='Le classement, les votes, les photos et le flan pâtissier.',
        faq=SITE_FAQ + FLAN_FAQ,
    ),
}

FAQ_BODY = '\n\n'.join([
    faq_section('Le classement', SITE_FAQ),
    faq_section('Le flan pâtissier', FLAN_FAQ),
    GUIDES_LIST,
])
