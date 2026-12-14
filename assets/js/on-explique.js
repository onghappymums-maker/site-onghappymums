/* =====================================================================
   ON EXPLIQUE — données et logique (utilisé par on-explique.html,
   les pages épisodes et l'accueil)
   Pour ajouter un épisode : copier un objet du tableau EPISODES,
   changer id / page / num / textes, déposer la vidéo dans assets/videos/
   et la miniature dans assets/img/, puis dupliquer une page
   on-explique-episode-XX.html en changeant data-episode et le titre.
   ===================================================================== */
{
const ICON={
 corps:'<path d="M12 4a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5Zm-5 7h10l-1.5 4H14v5h-4v-5H8.5L7 11Z"/>',
 dssr:'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"/>',
 consentement:'<path d="M7 12.5 10 15l7-7"/><circle cx="12" cy="12" r="9"/>',
 droits:'<path d="M12 3v18M5 7h14M5 7l-2.5 6a3 3 0 0 0 5 0L5 7Zm14 0-2.5 6a3 3 0 0 0 5 0L19 7Z"/>',
 prejuges:'<path d="M4 6h16v10H9l-5 4V6Z"/><path d="m9 9 6 4m0-4-6 4"/>',
 leadership:'<path d="M4 11v3a1 1 0 0 0 1 1h2l5 4V6L7 10H5a1 1 0 0 0-1 1Zm12-2a4 4 0 0 1 0 6m2-9a8 8 0 0 1 0 12"/>'
};
const COLLECTIONS=[
 {id:'corps',name:'Le corps et la santé',desc:'Anatomie, cycle, puberté : comprendre comment son corps fonctionne vraiment.',tint:'#f9e9ed'},
 {id:'dssr',name:'Santé sexuelle et reproductive',desc:'Des réponses claires et sans jugement sur la sexualité et la santé reproductive.',tint:'#fbe7e1'},
 {id:'consentement',name:'Consentement et relations',desc:'Limites, respect, relations saines : savoir dire, savoir entendre.',tint:'#f3e8df'},
 {id:'droits',name:'Droits des femmes et des filles',desc:'Connaître ses droits pour pouvoir les faire respecter.',tint:'#efe4ea'},
 {id:'prejuges',name:'Déconstruction des préjugés et des tabous',desc:'Les idées reçues reprises une par une et confrontées aux faits.',tint:'#f6e3e6'},
 {id:'leadership',name:'Leadership et société',desc:'Prendre la parole, prendre sa place, faire bouger les choses.',tint:'#ece6dc'}
];
const escAttr=v=>String(v).replace(/&/g,"&amp;").replace(/"/g,"&quot;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
const EPISODES=[
 {id:'ep-01',page:'on-explique-episode-01.html',num:'01',series:'Mythe ou réalité ?',title:"Les seins tombent-ils à cause des rapports sexuels ?",
  short:"Une idée reçue entendue partout, qui sert surtout à juger les femmes. On regarde à l'intérieur du sein pour comprendre ce qui change vraiment sa forme.",
  duration:88,video:'assets/videos/episode-01-seins.mp4',poster:'assets/img/ep01-miniature.jpg',
  collections:['prejuges','corps','dssr'],keywords:'seins poitrine tombent ligaments grossesse allaitement',quiz:null,
  myth:"« Si une femme a des rapports sexuels, ses seins finissent par tomber. »",
  reality:"Les rapports sexuels ne touchent aucune partie du sein. Ni un peu, ni pas du tout.",
  transcript:[[1,"On t'a déjà dit que si une femme a des rapports sexuels…"],[4,"… ses seins finissent par tomber ?"],[6,"Une tante, une copine, quelqu'un au quartier… on l'a toutes entendu."],[10.5,"Eh bien, c'est faux."],[12,"Les rapports sexuels ne font pas tomber les seins."],[14.5,"Ni un peu, ni pas du tout."],[16.5,"Pour comprendre, regardons à l'intérieur."],[19,"Un sein, c'est surtout de la graisse, des glandes mammaires,"],[22,"et de petits canaux qui transportent le lait après une naissance."],[25.5,"Tout ça tient grâce à des tissus de soutien,"],[28,"un peu comme des cordes souples : les ligaments."],[30.5,"Les rapports sexuels ne touchent à aucune de ces parties."],[33.5,"Et il n'existe pas un seul modèle de seins."],[36,"Certaines femmes ont de petits seins, d'autres des seins plus volumineux."],[39.5,"Certains sont ronds, d'autres en forme de poire."],[42.5,"Souvent, l'un est un peu plus grand que l'autre."],[44.5,"Et certains sont naturellement tombants, même chez une jeune fille."],[48,"Toutes ces formes sont normales."],[49.5,"Alors, qu'est-ce qui change vraiment l'apparence des seins ?"],[53,"La génétique, d'abord."],[54.5,"L'âge, parce que la peau et les ligaments se relâchent."],[57.5,"Les hormones. La grossesse."],[60,"Les variations de poids. Le tabac aussi."],[62.5,"Et bien sûr… la gravité."],[64,"Mais pas les rapports sexuels."],[66,"La forme de tes seins ne dit rien de ta vie sexuelle. Rien."],[69.5,"Alors arrêtons de juger le corps des femmes"],[72,"et de faire circuler de fausses informations."],[74,"Informons-nous. Déconstruisons les préjugés."],[77,"Chaque corps est différent, et chaque corps mérite le respect."]],
  sections:[
   {kind:'parts',eyebrow:'Vue en coupe',title:"De quoi est fait un sein",fig:['assets/img/ep01-anatomie.jpg',"Image extraite de l'épisode : un sein vu en coupe."],
    items:[["Le tissu graisseux","C'est lui qui donne au sein l'essentiel de son volume et de sa forme. Sa quantité varie d'une femme à l'autre, et chez la même femme selon son poids."],["Les glandes mammaires","Elles fabriquent le lait après une naissance. Le reste du temps, elles sont au repos."],["Les canaux galactophores","De petits tuyaux qui transportent le lait des glandes jusqu'au mamelon."],["Les ligaments de soutien","On les appelle aussi ligaments de Cooper. Ce sont des sortes de cordes souples qui tiennent le sein. Avec le temps, ils se détendent peu à peu."],["Le muscle pectoral","Il se trouve sous le sein, contre les côtes. Le sein repose dessus, mais ne contient pas de muscle."]]},
   {kind:'factors',eyebrow:'Ce qui joue vraiment',title:"Ce qui change vraiment leur apparence",fig:['assets/img/ep01-facteurs.jpg',"Image extraite de l'épisode : les facteurs qui modifient l'apparence des seins."],
    items:[["La génétique","La forme, la taille et la fermeté de départ viennent en grande partie de la famille."],["L'âge","La peau perd de son élasticité et les ligaments se relâchent. C'est la même chose pour tout le monde."],["Les hormones","Puberté, cycle, contraception, ménopause : les seins changent avec elles."],["La grossesse","Les seins gonflent puis dégonflent. Les études montrent que c'est la grossesse qui compte, pas l'allaitement, souvent accusé à tort."],["Le poids","Prendre et perdre du poids étire la peau et fait varier la graisse du sein."],["Le tabac","Il abîme les fibres qui rendent la peau élastique."],["La gravité","Plus un sein est lourd, plus elle tire dessus. Rien d'anormal là-dedans."],["Les rapports sexuels","Aucun effet. Ils ne touchent ni la graisse, ni les glandes, ni les ligaments.",1]]},
   {kind:'figure',eyebrow:'Diversité',title:"Il n'existe pas un seul modèle de seins",fig:['assets/img/ep01-formes.jpg',"Image extraite de l'épisode : différentes formes de seins, toutes normales."],
    notes:["<b>Toutes ces formes sont normales.</b> Petits, volumineux, ronds, en forme de poire, asymétriques : il est même courant qu'un sein soit un peu plus grand que l'autre, et certains seins sont naturellement tombants dès l'adolescence. La forme de tes seins ne dit rien de ta vie sexuelle."]}
  ],
  keep:["La forme de tes seins ne dit rien de ta vie sexuelle.","Génétique, âge, hormones, grossesse, poids, tabac et gravité changent leur apparence. Les rapports sexuels, non.","Chaque corps est différent, et chaque corps mérite le respect."]},
 {id:'ep-02',page:'on-explique-episode-02.html',num:'02',series:'Mythe ou réalité ?',title:"Une femme avec des poils manque-t-elle de féminité ?",
  short:"Des poils sur les bras, les jambes ou au-dessus de la lèvre, et les remarques tombent. On regarde sous la peau pour voir d'où ils viennent, et ce qui mérite vraiment l'avis d'un soignant.",
  duration:93.7,video:'assets/videos/episode-02-poils.mp4',poster:'assets/img/ep02-miniature.jpg',
  collections:['prejuges','corps','dssr'],keywords:'poils pilosité féminité follicule duvet hormones SOPK hirsutisme épilation',quiz:null,
  myth:"« Une femme avec des poils, ça ne fait pas féminin. »",
  reality:"Avoir des poils n'enlève rien à la féminité. Toutes les femmes en ont, en quantité et en couleur différentes.",
  transcript:[[1.2, "On t'a déjà dit qu'une femme avec des poils, ça ne fait pas « féminin » ?"], [4.8, "Des poils sur les bras, sur les jambes, au-dessus de la lèvre…"], [8.6, "… et tout de suite, les remarques arrivent."], [10.6, "Eh bien, c'est faux."], [12.0, "Avoir des poils n'enlève rien à ta féminité."], [14.6, "Rien du tout."], [15.6, "Pour comprendre, regardons sous la peau."], [18.0, "Chaque poil pousse à partir d'une petite poche : le follicule pileux."], [22.4, "Certains donnent un duvet fin et clair, presque invisible."], [26.0, "D'autres donnent des poils plus épais et plus foncés."], [28.8, "Tout le monde a des follicules : les femmes comme les hommes."], [32.2, "Et chaque femme est différente."], [34.0, "Certaines ont très peu de poils, d'autres beaucoup."], [36.8, "Certaines ont des poils fins, d'autres des poils épais, clairs ou foncés."], [41.0, "Tout ça, c'est normal."], [42.6, "Alors, qu'est-ce qui décide de la quantité de poils ?"], [45.6, "La génétique, d'abord."], [47.0, "Les hormones aussi :"], [48.4, "toutes les femmes fabriquent un peu d'hormones dites « masculines ». C'est naturel."], [52.4, "La puberté. La grossesse."], [54.6, "Et parfois certains médicaments."], [56.2, "Mais pas ta féminité."], [57.8, "Une seule chose à surveiller :"], [59.4, "si des poils apparaissent tout d'un coup,"], [61.8, "ou en grande quantité sur le visage, le torse ou le dos,"], [64.4, "parles-en à un professionnel de santé."], [66.6, "C'est parfois le signe d'un déséquilibre hormonal,"], [69.2, "comme le syndrome des ovaires polykystiques, qui se soigne."], [72.2, "Pour le reste, garder ses poils ou les enlever, c'est ton choix."], [75.6, "Pas une obligation."], [76.8, "Alors arrêtons de juger le corps des femmes."], [79.4, "Informons-nous. Déconstruisons les préjugés."], [82.0, "Chaque corps est différent, et chaque corps mérite le respect."]],
  sections:[
   {kind:'parts',eyebrow:'Vue en coupe',title:"D'où vient un poil",fig:['assets/img/ep02-anatomie.jpg',"Image extraite de l'épisode : la peau vue en coupe, avec un follicule pileux."],
    items:[["Le follicule pileux","Une petite poche dans la peau. C'est de là que pousse chaque poil."],["Le duvet","Un poil fin et clair, presque invisible. Il couvre une grande partie du corps."],["Le poil plus épais","Plus épais et plus foncé que le duvet. On le trouve par exemple sous les bras, sur le pubis ou sur les jambes."],["Chez tout le monde","Les femmes comme les hommes ont des follicules. Avoir des poils n'a rien de masculin."]]},
   {kind:'figure',eyebrow:'Diversité',title:"Tout ça, c'est normal",fig:['assets/img/ep02-diversite.jpg',"Image extraite de l'épisode : différents types de pilosité, tous normaux."],
    notes:["<b>Il n'y a pas une seule pilosité « normale ».</b> Certaines femmes ont très peu de poils, d'autres beaucoup. Ils peuvent être fins ou épais, clairs ou foncés. Ce qu'on trouve acceptable ou non dépend surtout de la culture et des modes, pas de la santé."]},
   {kind:'factors',eyebrow:'Ce qui joue vraiment',title:"Ce qui décide de la quantité de poils",fig:['assets/img/ep02-facteurs.jpg',"Image extraite de l'épisode : ce qui influence la pilosité."],
    items:[["La génétique","La quantité, l'épaisseur et la couleur des poils se transmettent souvent dans la famille."],["Les hormones","Toutes les femmes fabriquent un peu d'hormones dites « masculines », les androgènes. C'est naturel."],["La puberté","C'est à ce moment que les poils plus épais apparaissent, sous les bras et sur le pubis."],["La grossesse","Les changements hormonaux peuvent modifier la pilosité pendant cette période."],["Certains médicaments","Quelques traitements peuvent faire pousser davantage de poils."],["La féminité","Aucun rapport. Le nombre de poils ne dit rien de qui tu es.",1]]},
   {kind:'figure',eyebrow:'À surveiller',title:"Quand en parler à un soignant",fig:['assets/img/ep02-surveiller.jpg',"Image extraite de l'épisode : les signes qui méritent une consultation."],
    notes:["<b>Une seule chose à surveiller.</b> Si des poils apparaissent tout d'un coup, ou en grande quantité sur le visage, le torse ou le dos, parles-en à un professionnel de santé. C'est parfois le signe d'un déséquilibre hormonal, comme le syndrome des ovaires polykystiques (SOPK). Il se soigne.","<b>Pour le reste, c'est ton choix.</b> Garder ses poils ou les enlever : personne n'a à décider à ta place."]}
  ],
  keep:["Avoir des poils n'enlève rien à ta féminité.","Génétique, hormones, puberté, grossesse et certains médicaments jouent sur la pilosité.","Des poils qui apparaissent d'un coup sur le visage, le torse ou le dos : on en parle à un soignant."]},
 {id:'ep-03',page:'on-explique-episode-03.html',num:'03',series:'Mythe ou réalité ?',title:"Le vagin s'élargit-il avec trop de partenaires ?",
  short:"Cette phrase sert à juger les filles sur leur vie sexuelle. On regarde comment le vagin est fait et ce qui peut réellement le changer avec le temps.",
  duration:91,video:'assets/videos/episode-03-vagin.mp4',poster:'assets/img/ep03-miniature.jpg',
  collections:['prejuges','corps','dssr'],keywords:'vagin partenaires rapports élastique plancher pelvien accouchement ménopause',quiz:null,
  myth:"« Le vagin d'une fille s'élargit si elle a trop de rapports, surtout avec plusieurs partenaires. »",
  reality:"Le vagin ne s'use pas et ne garde pas le compte des partenaires. Leur nombre ne change pas sa taille.",
  transcript:[[1,"On t'a déjà dit que le vagin d'une fille s'élargit si elle a trop de rapports sexuels ?"],[5,"Et encore plus si elle a eu plusieurs partenaires…"],[7.5,"Cette phrase, on l'entend partout."],[9.5,"Et elle sert surtout à juger les filles."],[12,"Eh bien, c'est faux."],[13.5,"Le vagin ne s'use pas, et il ne garde pas le compte des partenaires."],[17,"Pour comprendre, regardons comment il est fait."],[19.5,"Le vagin est un canal fait de muscles et de tissus très élastiques."],[23.5,"Au repos, ses parois se touchent presque."],[26,"Il est souple, comme un élastique."],[28,"Il peut s'étirer, par exemple quand une femme est excitée ou pendant un accouchement…"],[32.5,"… puis il reprend sa forme."],[34,"Un élastique de bonne qualité ne se détend pas parce qu'on l'utilise."],[38,"Le vagin, c'est pareil."],[39.5,"Le nombre de rapports ou de partenaires ne change pas sa taille."],[43,"Alors, qu'est-ce qui peut vraiment le changer avec le temps ?"],[46,"L'accouchement par voie basse, surtout s'il y en a eu plusieurs."],[49,"L'âge et la ménopause, quand les hormones diminuent."],[52,"Et un plancher pelvien plus faible : les muscles qui soutiennent le vagin."],[57,"La bonne nouvelle, c'est que ces muscles se renforcent"],[59.5,"avec des exercices simples, à n'importe quel âge."],[62,"Mais le nombre de partenaires ? Aucun effet."],[64.5,"Et si on sent la différence d'une fois à l'autre, c'est normal."],[68,"Le stress, la détente ou l'excitation changent la sensation."],[71.5,"Le corps n'est pas une machine."],[73,"Alors arrêtons d'utiliser des mensonges pour juger la vie des femmes."],[77,"Informons-nous. Déconstruisons les préjugés."],[80,"Chaque corps est différent, et chaque corps mérite le respect."]],
  sections:[
   {kind:'parts',eyebrow:'Vue de face',title:"Comment est fait le vagin",fig:['assets/img/ep03-anatomie.jpg',"Image extraite de l'épisode : l'utérus, le col et le vagin vus de face."],
    items:[["L'utérus","L'organe où grandit un bébé pendant la grossesse. C'est aussi de là que viennent les règles."],["Le col de l'utérus","Le passage entre l'utérus et le vagin, tout au fond."],["Le vagin","Un canal de muscles et de tissus très élastiques, qui relie le col à l'extérieur du corps."],["Des parois souples","Au repos, elles se touchent presque. Pendant l'excitation, le vagin s'allonge et s'élargit, puis il reprend sa forme. Comme un élastique de bonne qualité, il ne se détend pas parce qu'on s'en sert."]]},
   {kind:'factors',eyebrow:'Ce qui joue vraiment',title:"Ce qui peut le changer avec le temps",fig:['assets/img/ep03-facteurs.jpg',"Image extraite de l'épisode : ce qui peut modifier le vagin avec le temps."],
    items:[["L'accouchement","Par voie basse, surtout après plusieurs naissances. Les tissus ont été très étirés et peuvent garder un peu de cette souplesse."],["L'âge et la ménopause","Quand les hormones diminuent, la paroi du vagin devient plus fine et moins lubrifiée."],["Le plancher pelvien","Ce sont les muscles qui soutiennent le vagin, la vessie et l'utérus. S'ils sont plus faibles, les sensations changent."],["Le nombre de partenaires","Aucun effet. Ni le nombre de rapports, ni le nombre de personnes.",1]],
    notes:["<b>La bonne nouvelle :</b> les muscles du plancher pelvien se renforcent avec des exercices simples, à n'importe quel âge. Une sage-femme ou un kinésithérapeute peut montrer comment faire. En cas de fuites urinaires ou de sensation de pesanteur, parlez-en à un ou une professionnelle de santé.","<b>Et si la sensation change d'une fois à l'autre ?</b> C'est normal. Le stress, la détente ou l'excitation modifient ce qu'on ressent. Le corps n'est pas une machine, et ces variations ne disent rien du passé d'une personne."]}
  ],
  keep:["Le vagin ne s'use pas et ne compte pas les partenaires.","Accouchement, âge, ménopause et plancher pelvien peuvent le modifier. Le nombre de rapports, non.","Chaque corps est différent, et chaque corps mérite le respect."]},
 {id:'ep-04',page:'on-explique-episode-04.html',num:'04',series:'Mythe ou réalité ?',title:"Une maman qui a grossi ne prend-elle pas soin d'elle ?",
  short:"« Depuis qu'elle a accouché, elle s'est laissée aller. » Beaucoup de mamans l'ont entendu. On regarde ce que le corps a porté pendant neuf mois, et le temps qu'il lui faut ensuite.",
  duration:106.8,video:'assets/videos/episode-04-corps-apres-accouchement.mp4',poster:'assets/img/ep04-miniature.jpg',
  collections:['prejuges','corps','dssr'],keywords:'accouchement poids grossesse maman post-partum allaitement dépression thyroïde',quiz:null,
  myth:"« Une femme qui a pris du poids après son accouchement ne prend pas soin d'elle. »",
  reality:"Prendre du poids après un accouchement, ce n'est pas de la négligence. C'est le corps qui a fait un travail immense.",
  transcript:[[1,"On t'a déjà dit qu'une femme qui a pris du poids après son accouchement ne prend pas soin d'elle ?"],[5.5,"« Depuis qu'elle a accouché, elle s'est laissée aller. »"],[8,"Cette phrase, beaucoup de mamans l'ont entendue."],[11.5,"Parfois même dans leur propre famille."],[13.5,"Eh bien, c'est faux."],[15,"Prendre du poids après un accouchement, ce n'est pas de la négligence."],[19,"C'est le corps qui a fait un travail immense."],[21.5,"Pour comprendre, revenons à la grossesse."],[24,"Pendant neuf mois, le corps change pour porter le bébé."],[27.5,"Il y a le bébé, bien sûr, mais aussi le placenta, le liquide amniotique,"],[32,"plus de sang dans le corps…"],[33.5,"et des réserves que le corps garde pour nourrir l'enfant après la naissance."],[38,"Ces réserves ne sont pas un défaut. Elles sont prévues par la nature."],[41.5,"Après l'accouchement, tout ça ne disparaît pas en quelques jours."],[45,"Le corps a besoin de plusieurs mois, parfois plus d'un an, pour retrouver un nouvel équilibre."],[50.5,"Et chaque femme va à son rythme."],[52.5,"Alors, qu'est-ce qui joue vraiment ?"],[54.5,"Les hormones, qui restent bouleversées pendant un moment."],[57.5,"Le manque de sommeil, avec les nuits coupées."],[60,"L'allaitement, qui donne souvent très faim."],[62.5,"Le stress, la fatigue, le peu de temps pour soi."],[66,"La génétique. Et parfois des problèmes de santé,"],[69,"comme un souci de thyroïde."],[70.5,"Mais pas un manque de volonté."],[72.5,"Une nouvelle maman a besoin de soutien, pas de remarques."],[76,"Si elle se sent très triste, épuisée ou dépassée pendant longtemps,"],[80,"elle peut en parler à un professionnel de santé."],[82.5,"La dépression après l'accouchement existe, et elle se soigne."],[86,"Son corps a porté la vie. Il n'a rien à prouver à personne."],[90,"Alors arrêtons de juger le corps des mamans."],[92.5,"Informons-nous. Déconstruisons les préjugés."],[95.5,"Chaque corps est différent, et chaque corps mérite le respect."]],
  sections:[
   {kind:'parts',eyebrow:'Pendant 9 mois',title:"Ce que porte le corps",fig:['assets/img/ep04-anatomie.jpg',"Image extraite de l'épisode : ce que le corps porte pendant la grossesse."],
    items:[["Le bébé","Il grandit pendant neuf mois."],["Le placenta","Il nourrit le bébé."],["Le liquide amniotique","Il protège le bébé."],["Plus de sang","Le volume de sang augmente pendant la grossesse."],["Des réserves","Le corps les garde pour nourrir l'enfant après la naissance. Elles ne sont pas un défaut : elles sont prévues par la nature."]]},
   {kind:'figure',eyebrow:'Après la naissance',title:"Le corps a besoin de temps",fig:['assets/img/ep04-temps.jpg',"Image extraite de l'épisode : le temps de retour à l'équilibre après l'accouchement."],
    notes:["<b>Rien ne disparaît en quelques jours.</b> À la naissance, le corps commence à changer. Pendant plusieurs mois, il trouve peu à peu un nouvel équilibre. Il lui faut parfois plus d'un an, et c'est tout à fait normal.","<b>Chaque femme va à son rythme.</b> Comparer son corps à celui d'une autre maman n'a pas de sens."]},
   {kind:'factors',eyebrow:'Ce qui joue vraiment',title:"Ce qui influence le poids après l'accouchement",fig:['assets/img/ep04-facteurs.jpg',"Image extraite de l'épisode : les facteurs qui jouent après l'accouchement."],
    items:[["Les hormones","Elles restent bouleversées pendant un moment après la naissance."],["Le manque de sommeil","Les nuits coupées pèsent sur tout l'organisme."],["L'allaitement","Il donne souvent très faim."],["Le stress et la fatigue","Avec peu de temps pour soi, prendre soin de son corps devient difficile."],["La génétique","Chaque corps réagit différemment à la grossesse."],["Un souci de santé","Par exemple un problème de thyroïde."],["Un manque de volonté","Ce n'est pas la cause. Juger une maman sur son poids ne l'aide en rien.",1]],
    notes:["<b>Une nouvelle maman a besoin de soutien, pas de remarques.</b> Si elle se sent très triste, épuisée ou dépassée pendant longtemps, elle peut en parler à un professionnel de santé. La dépression après l'accouchement existe, et elle se soigne."]}
  ],
  keep:["Prendre du poids après un accouchement n'est pas de la négligence : le corps a fait un travail immense.","Il lui faut plusieurs mois, parfois plus d'un an, pour retrouver un nouvel équilibre.","Une nouvelle maman a besoin de soutien, pas de remarques."]},
 {id:'ep-05',page:'on-explique-episode-05.html',num:'05',series:'Mythe ou réalité ?',title:"Après 40 ans, les femmes ne ressentent-elles plus rien ?",
  short:"« À son âge, c'est fini, ces choses-là. » Beaucoup de femmes finissent par y croire. On regarde ce que la ménopause change vraiment, et ce qui influence le désir à tout âge.",
  duration:91.5,video:'assets/videos/episode-05-desir-apres-40-ans.mp4',poster:'assets/img/ep05-miniature.jpg',
  collections:['prejuges','dssr','corps'],keywords:'désir plaisir 40 ans ménopause œstrogènes sécheresse vaginale lubrifiant âge',quiz:null,
  myth:"« Après 40 ans, les femmes ne ressentent plus rien. »",
  reality:"Le désir et le plaisir n'ont pas de date d'expiration.",
  transcript:[[1,"On t'a déjà dit qu'après 40 ans, les femmes n'ont plus envie…"],[4.5,"… qu'elles ne ressentent plus rien ?"],[6,"« À son âge, c'est fini, ces choses-là. »"],[8.5,"On l'entend souvent. Et beaucoup de femmes finissent par y croire."],[12,"Eh bien, c'est faux."],[13.5,"Le désir et le plaisir n'ont pas de date d'expiration."],[17,"Pour comprendre, regardons ce qui change vraiment."],[19.5,"Autour de la quarantaine ou de la cinquantaine, le corps se prépare à la ménopause."],[24.5,"Les hormones, surtout les œstrogènes, diminuent petit à petit."],[28,"Ça peut changer certaines choses. Mais ça n'éteint pas le désir."],[31.5,"Parfois, la muqueuse du vagin devient plus sèche,"],[34,"et les rapports peuvent devenir inconfortables."],[36.5,"La bonne nouvelle, c'est que ça se soigne."],[39,"Il existe des solutions simples, comme les lubrifiants ou certains traitements."],[43,"Un professionnel de santé peut aider."],[45,"Alors, qu'est-ce qui influence vraiment le désir, à tout âge ?"],[48.5,"La fatigue. Le stress et la charge mentale."],[52,"La santé et certains médicaments."],[54.5,"La relation avec le partenaire."],[56,"Et la façon dont on se sent dans son corps."],[58.5,"Mais pas l'âge à lui seul."],[60.5,"Certaines femmes disent même qu'elles se sentent plus libres après 40 ans."],[64,"Elles se connaissent mieux,"],[65.5,"elles savent ce qu'elles aiment, et elles n'ont plus peur de dire ce qu'elles veulent."],[68.5,"Chaque femme est différente."],[70.5,"Avoir plus ou moins envie, à n'importe quel âge, c'est normal."],[74,"Alors arrêtons de dire aux femmes que leur corps a une date de péremption."],[77.5,"Informons-nous. Déconstruisons les préjugés."],[80,"Chaque corps est différent, et chaque corps mérite le respect."]],
  sections:[
   {kind:'figure',eyebrow:'Ce qui change vraiment',title:"Les hormones baissent, le désir reste",fig:['assets/img/ep05-hormones.jpg',"Image extraite de l'épisode : la baisse des œstrogènes autour de la ménopause, et le désir qui se maintient."],
    notes:["<b>Autour de la quarantaine ou de la cinquantaine, le corps se prépare à la ménopause.</b> Les hormones, surtout les œstrogènes, diminuent petit à petit.","<b>Ça peut changer certaines choses, mais ça n'éteint pas le désir.</b> L'âge, à lui seul, ne décide pas de ce qu'une femme ressent."]},
   {kind:'figure',eyebrow:'Un changement qui se soigne',title:"Parfois, le vagin devient plus sec",fig:['assets/img/ep05-secheresse.jpg',"Image extraite de l'épisode : la sécheresse vaginale et les solutions possibles."],
    notes:["<b>La muqueuse du vagin peut devenir plus sèche</b>, et les rapports peuvent devenir inconfortables.","<b>La bonne nouvelle : ça se soigne.</b> Il existe des solutions simples, comme les lubrifiants ou certains traitements. Un professionnel de santé peut aider à choisir ce qui convient."]},
   {kind:'factors',eyebrow:'À tout âge',title:"Ce qui influence vraiment le désir",fig:['assets/img/ep05-facteurs.jpg',"Image extraite de l'épisode : ce qui influence le désir, à tout âge."],
    items:[["La fatigue","Quand le corps est épuisé, l'envie baisse, à 25 ans comme à 50."],["Le stress et la charge mentale","Penser à tout, tout le temps, laisse peu de place au désir."],["La santé et certains médicaments","Certains traitements peuvent jouer sur l'envie. Un professionnel de santé peut en parler."],["La relation avec le partenaire","La qualité du lien compte beaucoup."],["L'image de soi","La façon dont on se sent dans son corps."],["L'âge à lui seul","Ce n'est pas lui qui éteint le désir.",1]],
    notes:["<b>Plus libres après 40 ans.</b> Certaines femmes disent même qu'elles se sentent plus libres : elles se connaissent mieux, savent ce qu'elles aiment et n'ont plus peur de dire ce qu'elles veulent.","<b>Chaque femme est différente.</b> Avoir plus ou moins envie, à n'importe quel âge, c'est normal."]}
  ],
  keep:["Le désir et le plaisir n'ont pas de date d'expiration.","La baisse des hormones peut changer certaines choses, et la sécheresse vaginale se soigne.","Avoir plus ou moins envie, à n'importe quel âge, c'est normal."]},
 {id:'ep-06',page:'on-explique-episode-06.html',num:'06',series:'Mythe ou réalité ?',title:"L'excision fait-elle d'une fille une vraie femme ?",
  short:"« C'est la tradition », « ça la rend propre », « ça la rend sage ». On reprend ces phrases une par une, on explique ce qu'est l'excision, ce qu'elle fait au corps et ce que dit la loi ivoirienne.",
  duration:108,video:'assets/videos/episode-06-excision.mp4',poster:'assets/img/ep06-miniature.jpg',
  collections:['prejuges','droits','dssr','corps'],keywords:'excision mutilations génitales féminines MGF tradition loi 1998 Constitution 1308 116 protection',quiz:null,
  myth:"« Une fille doit être excisée pour devenir une vraie femme. »",
  reality:"L'excision ne fait pas d'une fille une femme. C'est une mutilation, sans aucun bénéfice pour la santé, interdite en Côte d'Ivoire.",
  transcript:[[1.1, "On t'a déjà dit qu'une fille doit être excisée pour devenir une vraie femme ?"], [4.5, "« C'est la tradition. » « Ça la rend propre. » « Ça la rend sage. »"], [8.5, "Ces phrases, beaucoup de familles les ont entendues, et parfois répétées sans savoir."], [13.2, "Eh bien, c'est faux."], [14.7, "L'excision ne fait pas d'une fille une femme."], [17.3, "Une fille devient une femme en grandissant, avec un corps entier."], [21.0, "Pour comprendre, il faut savoir ce qu'est l'excision."], [23.8, "C'est une mutilation :"], [25.2, "on coupe une partie des organes génitaux d'une fille, sans aucune raison médicale."], [29.4, "Ça n'apporte rien à la santé. Rien du tout."], [32.1, "Par contre, ça peut faire beaucoup de mal."], [34.5, "Sur le moment : des douleurs très fortes, des saignements, des infections."], [38.9, "Plus tard : des difficultés pour uriner, des douleurs pendant les règles ou pendant les rapports,"], [43.9, "des complications à l'accouchement."], [45.6, "Et des blessures qu'on ne voit pas : la peur, le traumatisme, la tristesse."], [50.3, "« Ça rend propre » ? Faux. Le corps d'une fille est propre tel qu'il est."], [54.7, "« Ça rend fidèle, ça calme le désir » ? Faux."], [57.8, "Le respect et la fidélité ne se coupent pas avec une lame."], [61.2, "Et la tradition ne doit jamais faire souffrir un enfant."], [64.4, "En Côte d'Ivoire, l'excision est interdite par la loi depuis 1998."], [69.2, "Elle est aussi interdite par la Constitution."], [71.6, "Celles et ceux qui la pratiquent, ou qui la font pratiquer, risquent la prison."], [75.7, "Si tu as été excisée, écoute bien :"], [78.0, "tu es une femme entière. Tu n'as rien fait de mal."], [81.4, "Et des soins et un accompagnement existent."], [83.9, "Tu peux en parler à un professionnel de santé."], [86.2, "Si une fille autour de toi est en danger, tu peux appeler gratuitement le 1308,"], [91.1, "ou le 116 pour les enfants."], [92.7, "Protégeons nos filles. Informons-nous. Déconstruisons les préjugés."], [97.0, "Chaque corps mérite d'être protégé et respecté."]],
  sections:[
   {kind:'figure',eyebrow:'Pour comprendre',title:"Qu'est-ce que l'excision ?",fig:['assets/img/ep06-definition.jpg',"Image extraite de l'épisode : la définition de l'excision."],
    notes:["<b>C'est une mutilation.</b> On coupe une partie des organes génitaux d'une fille, sans aucune raison médicale. L'Organisation mondiale de la Santé le dit clairement : l'excision n'apporte aucun bénéfice pour la santé."]},
   {kind:'factors',eyebrow:'Les conséquences',title:"Ce que ça peut faire",fig:['assets/img/ep06-effets.jpg',"Image extraite de l'épisode : les conséquences de l'excision."],
    items:[["Sur le moment","Des douleurs très fortes, des saignements, des infections."],["Plus tard","Des difficultés pour uriner, des douleurs pendant les règles ou pendant les rapports, des complications à l'accouchement."],["Ce qu'on ne voit pas","La peur, le traumatisme, la tristesse. Ces blessures-là comptent aussi."],["Un bénéfice pour la santé ?","Aucun.",1]]},
   {kind:'factors',eyebrow:'Idées reçues',title:"Trois phrases, trois réponses",fig:['assets/img/ep06-idees-recues.jpg',"Image extraite de l'épisode : trois idées reçues sur l'excision."],
    items:[["« Ça rend propre »","Faux. Le corps d'une fille est propre tel qu'il est."],["« Ça rend fidèle, ça calme le désir »","Faux. Le respect et la fidélité ne se coupent pas avec une lame."],["« C'est la tradition »","La tradition ne doit jamais faire souffrir un enfant."]]},
   {kind:'figure',eyebrow:'Ce que dit la loi',title:"Interdite en Côte d'Ivoire",fig:['assets/img/ep06-loi.jpg',"Image extraite de l'épisode : ce que dit la loi ivoirienne."],
    notes:["<b>Depuis 1998, l'excision est interdite par la loi.</b> La loi n° 98-757 du 23 décembre 1998 punit les mutilations génitales féminines. La Constitution de 2016 les interdit aussi, dans son article 5.","<b>La prison est possible</b> pour celles et ceux qui la pratiquent, mais aussi pour celles et ceux qui la font pratiquer."]},
   {kind:'figure',eyebrow:'Si tu as été excisée',title:"Tu n'as rien fait de mal",fig:['assets/img/ep06-aide.jpg',"Image extraite de l'épisode : où trouver de l'aide."],
    notes:["<b>Tu es une femme entière.</b> Des soins et un accompagnement existent. Tu peux en parler à un professionnel de santé.","<b>Une fille autour de toi est en danger ?</b> Appelle gratuitement le <b>1308</b>, la ligne verte contre les violences basées sur le genre, ouverte 24 h sur 24. Pour un enfant, appelle le <b>116</b>."]}
  ],
  keep:["L'excision ne fait pas d'une fille une femme. Elle n'apporte rien à la santé.","En Côte d'Ivoire, elle est interdite par la loi depuis 1998 et par la Constitution.","Une fille en danger : 1308, ou 116 pour les enfants. C'est gratuit."]}
];

const $=s=>document.querySelector(s);
const colName=id=>(COLLECTIONS.find(c=>c.id===id)||{}).name||'';
const fmt=t=>Math.floor(t/60)+':'+String(Math.floor(t%60)).padStart(2,'0');
const durTxt=t=>`${Math.floor(t/60)} min ${String(Math.round(t%60)).padStart(2,'0')}`;
const norm=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
const svg=id=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICON[id]}</svg>`;
const count=id=>EPISODES.filter(e=>e.collections.includes(id)).length;
const latest=[...EPISODES].sort((a,b)=>b.num.localeCompare(a.num))[0];
const card=e=>`<article class="ep-card"><a class="ep-thumb" href="${e.page}" aria-label="Regarder l'épisode ${e.num} : ${e.title}"><img src="${e.poster}" alt="" loading="lazy" width="1280" height="720"><span class="oe-play" aria-hidden="true"></span><span class="ep-dur">${durTxt(e.duration)}</span></a><div class="ep-body"><div class="ep-meta">Épisode ${e.num} · ${colName(e.collections[0])}</div><h3>${e.title}</h3><p>${e.short}</p><a class="btn" href="${e.page}">Regarder l'épisode <span class="arrow">↗</span></a></div></article>`;
const upcoming=`<div class="ep-card upcoming"><div class="ep-meta">Prochainement</div><h3>D'autres épisodes arrivent.</h3><p>Les nouvelles vidéos ON EXPLIQUE seront ajoutées ici au fil des publications.</p></div>`;

/* Épisode à la une (page ON EXPLIQUE et accueil) */
document.querySelectorAll('[data-oe-feature]').forEach(a=>{a.href=latest.page;const i=a.querySelector('img');if(i)i.src=latest.poster;const t=a.querySelector('[data-oe-title]');if(t)t.textContent=latest.title;const m=a.querySelector('[data-oe-meta]');if(m)m.textContent=`Épisode ${latest.num} · ${durTxt(latest.duration)}`});
const facts=$('#oe-facts');if(facts)facts.innerHTML=`<span><b>${EPISODES.length}</b>épisodes disponibles</span><span><b>${COLLECTIONS.length}</b>collections</span><span><b>100 %</b>transcrit</span>`;

/* Bibliothèque */
const grid=$('#ep-grid');let filter='all',query='';
function setFilter(id){filter=COLLECTIONS.some(c=>c.id===id)?id:'all';document.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',String(c.dataset.col===filter)));renderLib()}
function renderLib(){
 if(!grid)return;
 const q=norm(query.trim());
 const list=EPISODES.filter(e=>(filter==='all'||e.collections.includes(filter))&&(!q||norm([e.title,e.short,e.keywords,e.series,e.collections.map(colName).join(' '),e.transcript.map(l=>l[1]).join(' ')].join(' ')).includes(q)));
 const label=filter==='all'?'':` dans « ${colName(filter)} »`;
 $('#lib-count').textContent=list.length?`${list.length} épisode${list.length>1?'s':''}${label}${q?` pour « ${query.trim()} »`:''}`:'';
 if(!list.length){const soon=filter!=='all'&&!count(filter);grid.innerHTML=`<div class="lib-empty" style="grid-column:1/-1"><b>${soon?'Cette collection est en préparation.':'Aucun épisode ne correspond.'}</b>${soon?'Les premières vidéos de ce thème seront publiées ici.':'Essayez un autre mot ou affichez toutes les collections.'}</div>`;return}
 grid.innerHTML=list.map(card).join('')+(filter==='all'&&!q?upcoming:'');
}
if(grid){
 $('#chips').innerHTML=[{id:'all',name:'Tout'},...COLLECTIONS].map(c=>`<button type="button" class="chip" data-col="${c.id}" aria-pressed="${c.id==='all'}">${c.name}${c.id!=='all'&&count(c.id)?' ('+count(c.id)+')':''}</button>`).join('');
 $('#chips').addEventListener('click',e=>{const b=e.target.closest('.chip');if(b)setFilter(b.dataset.col)});
 $('#lib-q').addEventListener('input',e=>{query=e.target.value;renderLib()});
 const p=new URLSearchParams(location.search).get('collection');
 setFilter(p||'all');
 if(p)requestAnimationFrame(()=>$('#bibliotheque').scrollIntoView());
}
const cg=$('#col-grid');
if(cg){
 cg.innerHTML=COLLECTIONS.map(c=>{const n=count(c.id);return `<button type="button" class="col-card${n?'':' soon'}" data-col="${c.id}" style="--tint:${c.tint}"><span class="col-icon">${svg(c.id)}</span><span><span class="col-name">${c.name}</span><span class="col-desc">${c.desc}</span><span class="col-status">${n?n+(n>1?' épisodes':' épisode'):'En préparation'}</span></span></button>`}).join('');
 cg.addEventListener('click',e=>{const b=e.target.closest('.col-card');if(!b)return;setFilter(b.dataset.col);$('#bibliotheque').scrollIntoView({behavior:'smooth'})});
}
const homeGrid=$('#home-episodes');if(homeGrid)homeGrid.innerHTML=[...EPISODES].sort((a,b)=>a.num.localeCompare(b.num)).map(card).join('');

/* Page de lecture */
function sectionHTML(s){
 const fig=s.fig?`<figure class="pl-fig"><img src="${s.fig[0]}" alt="${s.fig[1]}" loading="lazy" width="1280" height="648"><figcaption>${s.fig[1]}</figcaption></figure>`:'';
 const notes=s.notes?`<div class="pl-notes">${s.notes.map(n=>`<div class="pl-note"><p>${n}</p></div>`).join('')}</div>`:'';
 let body='';
 if(s.kind==='parts')body=`<ol class="parts">${s.items.map(([b,p])=>`<li><div><b>${b}</b><p>${p}</p></div></li>`).join('')}</ol>`;
 if(s.kind==='factors')body=`<div class="factors">${s.items.map(([b,p,no])=>`<div class="factor${no?' no':''}"><b>${b}</b><p>${p}</p></div>`).join('')}</div>`;
 return `<div class="pl-block"><span class="eyebrow">${s.eyebrow}</span><h3>${s.title}</h3><div class="pl-two"><div>${body||fig}</div><div>${body?fig:notes}</div></div>${body?notes:''}</div>`;
}
const root=$('#player-root'),ep=EPISODES.find(e=>e.id===document.body.dataset.episode);
if(root&&ep){
 const others=EPISODES.filter(e=>e.id!==ep.id);
 root.innerHTML=`<div class="pl-head"><div class="pl-tags"><span>${durTxt(ep.duration)}</span>${ep.collections.map(c=>`<a href="on-explique.html?collection=${c}">${colName(c)}</a>`).join('')}</div></div>
 <div class="pl-grid">
  <div class="vwrap"><video id="pl-video" controls playsinline preload="metadata" poster="${ep.poster}"><source src="${ep.video}" type="video/mp4"><track kind="captions" srclang="fr" label="Français" src="${ep.video.replace(/\.mp4$/,'.vtt')}"></video><div class="vstate" id="pl-state" role="status" aria-live="polite"></div></div>
  <div class="transcript"><div class="tr-head"><h2>Transcription de la voix off</h2><label><input type="checkbox" id="tr-follow" checked> Suivi</label></div><ol class="tr-list" id="tr-list">${ep.transcript.map(([t,s],i)=>`<li><button type="button" class="tr-line" data-i="${i}" aria-label="Aller à ${fmt(t)} : ${escAttr(s)}"><span>${fmt(t)}</span>${s}</button></li>`).join('')}</ol></div>
 </div>
 <div class="verdict"><div class="v-myth"><small>Le mythe</small><p>${ep.myth}</p></div><div class="v-real"><small>La réalité</small><p>${ep.reality}</p></div></div>
 <div class="pl-sections">
  ${ep.sections.map(sectionHTML).join('')}
  <div class="keep"><div><span class="eyebrow">À retenir</span><h3>L'essentiel en trois phrases.</h3></div><ul>${ep.keep.map(k=>`<li>${k}</li>`).join('')}</ul></div>
  <div class="share-row" id="share-row"><strong>Partager cet épisode</strong></div>
  <div class="quiz-box"><div><span class="eyebrow">Tester ses connaissances</span><h3>Envie d'aller plus loin ?</h3><p>Quiz Dignité, la plateforme éducative de Happy Mum's, propose des questions sur le corps, les règles, les droits et les idées reçues.</p></div><a class="btn" href="https://quizdignite.org" target="_blank" rel="noopener noreferrer">Ouvrir Quiz Dignité <span class="arrow">↗</span></a></div>
  <div class="pl-block"><span class="eyebrow">Continuer</span><h3>Autres épisodes ON EXPLIQUE</h3><div class="next-grid">${others.map(card).join('')}${upcoming}</div></div>
 </div>`;
 const video=$('#pl-video'),st=$('#pl-state'),list=$('#tr-list'),btns=[...list.querySelectorAll('.tr-line')],follow=$('#tr-follow');let cur=-1,waitT;
 const show=(html,err)=>{st.innerHTML=html;st.className='vstate show'+(err?' error':'')};const hide=()=>{clearTimeout(waitT);st.className='vstate'};
 video.addEventListener('waiting',()=>{clearTimeout(waitT);waitT=setTimeout(()=>show('<div><div class="spin"></div>Chargement de la vidéo…</div>'),400)});
 ['playing','canplay','pause','seeked'].forEach(ev=>video.addEventListener(ev,hide));
 const fail=()=>show(`<div><b>La vidéo ne peut pas être lue pour le moment.</b><br>Vérifiez votre connexion, puis réessayez.<br><a href="${ep.video}" target="_blank" rel="noopener noreferrer">Ouvrir le fichier vidéo</a></div>`,1);
 video.addEventListener('error',fail);video.querySelector('source').addEventListener('error',fail);
 btns.forEach((b,i)=>b.addEventListener('click',()=>{video.currentTime=ep.transcript[i][0];const p=video.play();if(p&&p.catch)p.catch(()=>{})}));
 video.addEventListener('timeupdate',()=>{
  let i=-1;for(let j=0;j<ep.transcript.length;j++){if(video.currentTime>=ep.transcript[j][0]-.1)i=j;else break}
  if(i===cur)return;if(cur>=0)btns[cur].classList.remove('on');cur=i;
  if(i>=0){btns[i].classList.add('on');if(follow.checked){const b=btns[i];list.scrollTo({top:b.offsetTop-list.clientHeight/2+b.clientHeight/2,behavior:'smooth'})}}
 });
 const url=location.href.split('#')[0].split('?')[0],txt=`${ep.title} — ON EXPLIQUE, ONG Happy Mum's`,enc=encodeURIComponent;
 $('#share-row').insertAdjacentHTML('beforeend',`${navigator.share?'<button type="button" class="btn" id="sh-native">Partager</button>':''}<button type="button" class="btn secondary" id="sh-copy">Copier le lien</button><a class="btn secondary" target="_blank" rel="noopener noreferrer" href="https://wa.me/?text=${enc(txt+' '+url)}">WhatsApp</a><a class="btn secondary" target="_blank" rel="noopener noreferrer" href="https://www.facebook.com/sharer/sharer.php?u=${enc(url)}">Facebook</a><a class="btn secondary" target="_blank" rel="noopener noreferrer" href="https://www.linkedin.com/sharing/share-offsite/?url=${enc(url)}">LinkedIn</a><span class="share-msg" id="sh-msg" aria-live="polite"></span>`);
 const msg=$('#sh-msg');
 $('#sh-copy').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(url);msg.textContent='Lien copié.'}catch(e){msg.textContent=url}});
 const nb=$('#sh-native');if(nb)nb.addEventListener('click',()=>navigator.share({title:txt,url}).catch(()=>{}));
}
}
