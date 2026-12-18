import json, pathlib

TOTAL = 77
NOTE = "4,9"
# 0x72c4edcb3384add4 -> fiche Google Maps (cid)
CID = int("72c4edcb3384add4", 16)
GURL = "https://www.google.com/maps?cid=%d" % CID
WURL = "https://search.google.com/local/writereview?placeid=ChIJKd1c7XtbUQ0R1K2EM8vtxHI"

ALL = [
"Très bonne collaboration et communication très fluide avec Nicolas que je remercie et recommande vivement ! ¶ Il a fait mieux que ses concurrents et en très peu de temps.",
"J’ai contacté M. KEISER Pour une estimation de ma maison à Josse, En vue d’un projet immobilier à cours ou moyen terme ; ¶ J’ai été très satisfaite de son professionnalisme, ses compétences, son écoute et sa gentillesse. ¶ Je recommande vivement cette personne qui est de très bon conseil est disponible.",
"Très bonne collaboration.. Estimation faites sur GOURBERA.",
"Mme Tastet est une excellente conseillère, accompagnement et explications tres claires ! ¶ Merci encore pour cet accompagnement",
"Un grand merci à Elsa pour son accompagnement pendant notre achat, sa disponibilité et sa gentillesse. Merci à Nicolas pour la visite de courtoisie et la remise des clés. ¶ Une équipe au top en qui on peut avoir toute confiance.",
"Un accompagnement tres professionnel et une grande gentillesse MERCI NICOLAS",
"Merci à Nicolas qui a tout mis en œuvre et assurer un suivi sans faille pour que la vente se passe parfaitement. ¶ Très satisfait.",
"Très professionnel satisfaite de sa prestation",
"Merci pour nos échanges professionnels et très agréable !",
"Ultra réactif",
"Très bon contact avec Nicolas.. ¶ Accueil professionnel, souriant et disponible.... ¶ Personne tres compétente , agréable et impliqué... ¶ Je recommande vivement cette agence sur la Côte landaise...",
"Nous sommes ravis d'avoir concrétisé notre projet avec l'aide de Lisa Tastet. Elle a su être à l'écoute de nos critères dès le début et ne nous a proposé que des maisons parfaitement adaptées, ce qui nous a permis de trouver rapidement notre bonheur. ¶ Au-delà de la recherche, Lisa assure un suivi exemplaire : elle a fait le lien entre le courtier et le notaire à chaque étape, nous libérant d'une grosse charge mentale. Très réactive, elle prend toujours le temps de répondre précisément à toutes les questions. Un accompagnement professionnel et humain que nous recommandons sans hésiter !",
"Très bon contact avec Nicolas keyser qui sait trouver le bon positionnement et sait mettre en valeur cette maison tres chaleureuse. Il avait aussi bien indiqué l’aspect plus négatif de la localisation. En résumé, Un partenaire de choix",
"Nous avons réalisé notre projet grâce à Elsa Devert, qui a fait preuve à la fois d'un grand professionnalisme et de beaucoup d'humanité. Nous avons été touchés par son implication sans faille à nos côtés, sa transparence et son envie réelle de nous accompagner jusqu'au bout dans notre projet. Tous ses conseils se sont avérés très pertinents. Elle a été un intermédiaire impeccable entre nous et les vendeurs. Bref, un super agent!",
"Un grand Merci à Nicolas pour son accompagnement dans la recherche de notre maison de rêve dans les Landes, à Tosse. ¶ Sa connaissance du secteur nous a permis de trouver bien plus qu'une maison!!! Un vrai coup de cœur. ¶ Merci pour ton écoute, patience et efficacité. ¶ A très vite pour l'apéro!!!!!!",
"Information claire et complète. Il est à l'écoute. Merci",
"Nicolas is super friendly, helpful and flexible. It was also great to have such comprehensive online visit in the property with the 360 pictures. Very transparent and honest process where we felt comfortable and confident. Another benefit was fair property price in an overpriced market as Capbreton. Recommend!!",
"Nous avons pu réaliser notre projet immobilier grâce à Nicolas Keiser. Il s'est montré très disponible, très arrangeant et a su être un bon intermédiaire avec le vendeur. Il connait bien le marché local.",
"Agent très sérieux , expérience positive, mérite la confiance.",
"Je recommande cette agence ! Mon interlocuteur s'est montré très réactif et professionnel.",
"Je recommande chaleureusement Monsieur KEISER, Landes Immo 40, pour toute l'attention, le conseil et la prévenance dont il a fait preuve tout au long du processus d'achat de notre maison à Capbreton. Contactez le, il vous sera très précieux !!!",
"Sérieux, réactif, bienveillant et impliqué. Je recommande vivement.",
"Très bon accueil par Elsa DEVERT conseillère immobilière et nous la recommandons vivement pour vous accompagner dans vos futurs projets. Personne très sérieuse, ponctuelle et professionnelle qui aime son métier.",
"La vente s est très bien passée avec Nicolas qui a été disponible, réactif, pro et sympathique pendant plusieurs mois. Pour toutes ces raisons, je note et le recommanderais avec plaisir 🙂",
"Agent immobilier très professionnel, à l’écoute, et réactif.",
"Excellentes relations, bon travail, très à l’écoute et disponible, pour moi la mise en vente de ma maison avec Nicolas a été une bonne expérience.",
"Aurélie est très agréable  et très professionnelle je vous la recommande  vivement",
"Belle expérience en cours avec Monsieur Keizer. Très sympathique et professionnel",
"Je vous remercie vivement pour les conseils prodigués, votre écoute, et votre professionnalisme. N'hésitez pas à faire appel Nicolas Keiser pour vos projets immobiliers.",
"Nicolas a été l’agent immobilier parfait! ¶ Il nous a permis de trouver la maison de nos rêves! ¶ Patient, de très bons conseils et surtout ne nous a jamais pousse à l’achat! ¶ Nous le recommandons vraiment pour un achat sur Tosse! ¶ Encore un immense merci ¶ Et désolé du commentaire tardif! Nous étions trop occupés à tout mettre en place dans notre nouveau petit paradis!",
"bon pro, sérieux.",
"Excellent contact ¶ Nicolas Keiser a su trouver le bien qui nous correspondait ¶ L’accompagnement du début à la fin a été rigoureux ¶ Il était présent lors de toutes nos questions et informations ¶ Merci",
"Que dire de Mme Tastet Lisa? Si vous cherchez la perle rare, sachez que c’est elle! Communicante, discrète, douce, très à l’écoute, très efficace et rapide dans ses actions, elle sait repérer les besoins des acheteurs et des vendeurs et donc réaliser votre projet. Une force tranquille et rassurante. Je recommande! ¶ Merci!",
"Je recommande les services de Nicolas ! ¶ Très bon contact pour la vente de mon appartement sur Angresse",
"C’est un plaisir de collaborer avec Landes Immo 40. Nicolas est professionnel, agréable et réactif.",
"Bon contact, estimation correct, très professionnel. Je recommande. A mis en place une visite virtuelle dès le début, très pratique pour faire un premier tris dans les visites. Frais d'agence réduit.",
"Je tiens à remercier cette agence et tout particulièrement Elsa DEVERT pour son excellent accueil, son professionnalisme, ses bons conseils et sa disponibilité. Encore merci.",
"Agent sérieux , toujours disponible, nous a bien accompagné pour la vente de notre bien immobilier",
"Je tiens à remercier chaleureusement Nicolas pour son accompagnement particulièrement efficace dans la vente de ma maison à Tosse ! Son professionnalisme et sa motivation ont permis de trouver rapidement un acquéreur sérieux sans perte de temps et dans la bonne humeur. Il m'a également très bien accompagnée dans l'acquisition de ma nouvelle maison à Heugas.",
"Nous remercions Nicolas KEISER en particulier pour son engagement, ses eclairages et son entremise qui nous ont permis de concrétiser notre projet immobilier. Parfait !",
"Très bon accueil , disponible et arrangeant.",
"Excellent suivi et conseils qui m'ont permis la vente de mon bien",
"Professionnel sérieux avec une excellente expertise du marché . Merci  à lui de nous avoir accompagné dans la vente de notre maison sur Angresse.",
"Je suis très satisfait d’Aurélie qui a réalisé une bonne évaluation de mon appartement à Dax. Je la remercie pour la qualité de ses conseils",
"Agent immobilier très à l'écoute, la visite c'est très bien passée.",
"Je recommande !!!!",
"L’accueil a été très professionnel, souriant et toujours disponible pour répondre à nos interrogations, Monsieur Keiser est une personne compétente et très agréable. ¶ De plus, il a su nous accompagner et nous conseiller. Il a été un atout dans notre projet de rénovation en nous conseillant des artisans.",
"Merci à vous pour votre gentillesse, votre professionnalisme. Grâce à vous nous avons enfin notre maison de rêve. Un grand MERCI en  particulier pour Elsa qui a su nous guider, nous conseiller et pour sa disponibilité. ¶ Je vous conseille cette agence",
"Un professionnel investit, à l'écoute et qui a su parfaitement m'accompagner sur mon projet à Saubion. Je le recommande sans hésiter.",
"Agent particulièrement agréable et très à l’écoute. Aurelie est de bons conseils et possède une vision précise du projet.",
"Son accueil a été très professionnel souriant et toujours disponible pour répondre aux différents problème durant la vente ¶ A mis en place une visite virtuelle des le début excellent travail ¶ Monsieur Keiser est une personne compétente et très agréable ¶ Je recommande vivement pour tous vos projets",
"Très professionnelle",
"Très bonne expérience. Disponible et attentif. Nous a permis de vendre rapidement avec les attentes espérées et discutées.",
"Excellent accueil et accompagnement pendant toutes les visites de la part de Elsa et Nicolas, réponses très rapides et efficaces à toutes mes demandes. ¶ Conseils judicieux pour finaliser la transaction. ¶ Je conseille vivement.",
"Conseillère Immobilier dans les Landes, j ai pu travailler en équipe avec Nicolas sur plusieurs projets, notamment sur Angresse et Soustons. Il se montre très réactif et c est une personne honnête et à l écoute. Nous avons formé un beau duo! Je le recommande.",
"Nicolas est très sympa, disponible et connait bien son métier, la visite à Hossegor s'est bien déroulée.",
"Très satisfait de notre collaboration avec Landes Immo 40 pour les nombreuses visites faites dans le sud des Landes ! ¶ Notre achat s'est finalement porté sur cette merveilleuse maison à Hossegor. ¶ Un grand merci à Nicolas et toute son équipe pour leurs conseils et leur suivi.",
"Professionnel et réactif",
"Une agence immobilière au top ! Disponibilité, accompagnement et très bons conseils du début à la fin. Je les recommande sans hésitation à tous ceux qui cherchent un service de qualité.",
"Sérieux, disponible et à l'écoute. Son analyse est très professionnelle. A recommander sans hésiter.",
"Super accompagnement de la part de Nicolas. Sympathie, Disponibilité et professionnalisme le caractérise. ¶ Merci Nicolas, à bientôt pour la crémaillère 😉",
"Un sens de l'écoute et un professionnalisme qui mènent à bien nos projets",
"Super professionnel et très sympa la vente de notre maison à Heugas s'est très bien passée merci à Nicolaskeiser",
"Bonjour, ¶ Avec Immo40, le contact est très bien ¶ Un accompagnement qui vous soulage du stress de trouver un acquéreur pour votre bien et aussi pour trouver un bien qui a tous les critères recherchés. ¶ Merci à Monsieur Nicolas KEISER.",
]

# Sélection pour le carrousel de l'estimateur (vente / estimation)
CAR_IDX_TEXTS = [
 "Très bonne collaboration et communication",
 "J’ai contacté M. KEISER Pour une estimation",
 "Merci à Nicolas qui a tout mis en œuvre",
 "Excellentes relations, bon travail",
 "Bon contact, estimation correct",
 "Agent sérieux , toujours disponible",
 "Je tiens à remercier chaleureusement Nicolas",
 "Professionnel sérieux avec une excellente expertise",
 "Je suis très satisfait d’Aurélie",
 "Très bonne expérience. Disponible et attentif.",
 "Super professionnel et très sympa la vente",
 "La vente s est très bien passée",
]
CAR = []
for k in CAR_IDX_TEXTS:
    m = [r for r in ALL if r.startswith(k)]
    assert len(m) == 1, k
    CAR.append(m[0])

STAR = '<svg viewBox="0 0 24 24" width="{s}" height="{s}" aria-hidden="true"><path fill="#3c8d2f" d="M12 2l2.9 6.6 7.1.6-5.4 4.7 1.6 7-6.2-3.7-6.2 3.7 1.6-7L2 9.2l7.1-.6z"/></svg>'
GLOGO = '<svg viewBox="0 0 48 48" width="{s}" height="{s}" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.5 5.4 2.6 13.2l7.9 6.1C12.4 13.6 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.5 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.7c-.6 3-2.3 5.5-4.8 7.2l7.5 5.8c4.4-4.1 7.1-10.1 7.1-17.5z"/><path fill="#FBBC05" d="M10.5 28.7c-.5-1.4-.8-3-.8-4.7s.3-3.2.8-4.7l-7.9-6.1C.9 16.4 0 20.1 0 24s.9 7.6 2.6 10.8l7.9-6.1z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.5-5.8c-2.1 1.4-4.8 2.3-8.4 2.3-6.3 0-11.6-4.1-13.5-9.8l-7.9 6.1C6.5 42.6 14.6 48 24 48z"/></svg>'

def stars(s):
    return STAR.replace("{s}", str(s)) * 5

BADGE = r'''<!-- Avis Google - Landes Immo 40 (badge + fenêtre d'avis) - code autonome, sans service externe -->
<style>@media(max-width:480px){#li40-avis-badge{left:10px!important;bottom:12px!important}#li40-avis-open{padding:6px 9px!important;gap:2px!important}#li40-avis-open>svg{width:20px!important;height:20px!important}#li40-avis-open span{font-size:16px!important;gap:4px!important}#li40-avis-open span svg{width:14px!important;height:14px!important}}</style>
<div id="li40-avis-badge" style="position:fixed;left:18px;bottom:18px;z-index:99998;font-family:Lato,Arial,sans-serif;">
  <button type="button" id="li40-avis-open" aria-label="Ouvrir les avis Google, note __NOTE__ sur 5" style="display:flex;flex-direction:column;align-items:center;gap:4px;background:rgba(255,255,255,.92);border:0;border-radius:10px;padding:10px 16px;cursor:pointer;box-shadow:0 3px 12px rgba(0,0,0,.22);">
    __GLOGO24__
    <span style="display:flex;align-items:center;gap:6px;font-size:20px;font-weight:700;color:#222;line-height:1;">__NOTE__ <span style="display:inline-flex;gap:1px;">__STARS18__</span></span>
  </button>
</div>
<div id="li40-avis-modal" role="dialog" aria-modal="true" aria-label="Avis Google" style="display:none;position:fixed;inset:0;z-index:100000;background:rgba(0,0,0,.65);font-family:Lato,Arial,sans-serif;">
  <div style="position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(720px,94vw);max-height:88vh;max-height:88dvh;background:#fff;border-radius:16px;display:flex;flex-direction:column;overflow:hidden;">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;padding:18px 56px 18px 22px;border-bottom:1px solid #e6e6e6;">
      <div>
        <div style="display:flex;align-items:center;gap:8px;font-size:20px;color:#444;">__GLOGO26__ <span>Avis</span></div>
        <div style="display:flex;align-items:center;gap:8px;margin-top:6px;color:#222;font-size:18px;font-weight:700;">__NOTE__ <span style="display:inline-flex;gap:1px;">__STARS20__</span> <span style="font-size:13px;font-weight:400;color:#777;">(__TOTAL__)</span></div>
      </div>
      <a href="__GURL__" target="_blank" rel="noopener" style="background:#3c8d2f;color:#fff;text-decoration:none;font-weight:700;font-size:15px;border-radius:6px;padding:12px 22px;">Voir tous nos avis sur Google</a>
    </div>
    <button type="button" id="li40-avis-close" aria-label="Fermer" style="position:absolute;right:4px;top:2px;width:44px;height:44px;background:none;border:0;font-size:30px;line-height:1;cursor:pointer;color:#555;">&times;</button>
    <div id="li40-avis-list" style="overflow-y:auto;padding:6px 22px 18px;"></div>
    <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;padding:14px 22px;background:#f3f8f1;border-top:1px solid #dfe9db;">
      <span style="font-size:15px;color:#222;">Un projet réalisé avec nous ? <strong>Votre avis compte.</strong></span>
      <a href="__WURL__" target="_blank" rel="noopener" style="background:#fff;color:#3c8d2f;border:2px solid #3c8d2f;text-decoration:none;font-weight:700;font-size:15px;border-radius:6px;padding:9px 18px;">Laissez-nous un avis</a>
    </div>
  </div>
</div>
<script>
(function(){
var R=__DATA__;
var STAR='__STARSVG16__';
var list=document.getElementById('li40-avis-list');
var G='__GLOGO18__';
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
list.innerHTML=R.map(function(t){
  return '<div style="padding:16px 0;border-bottom:1px solid #eee;"><div style="display:flex;gap:1px;margin-bottom:8px;">'+STAR+STAR+STAR+STAR+STAR+'</div><div style="font-size:15px;line-height:1.55;color:#222;">'+esc(t).split(' \u00b6 ').join('<br>')+'</div><div style="margin-top:10px;">'+G+'</div></div>';
}).join('');
var m=document.getElementById('li40-avis-modal');
function open(){m.style.display='block';document.body.style.overflow='hidden';}
function close(){m.style.display='none';document.body.style.overflow='';}
document.getElementById('li40-avis-open').addEventListener('click',open);
document.getElementById('li40-avis-close').addEventListener('click',close);
m.addEventListener('click',function(e){if(e.target===m)close();});
document.addEventListener('keydown',function(e){if(e.key==='Escape')close();});
})();
</script>
'''

CAROUSEL = r'''<!-- Avis Google - Landes Immo 40 (carrousel pour la page Estimation) - code autonome -->
<section id="li40-avis-car" style="max-width:1100px;margin:-60px auto 40px;position:relative;z-index:2;padding:0 16px;font-family:Lato,Arial,sans-serif;">
  <div style="text-align:center;margin-bottom:22px;">
    <h2 style="margin:0 0 8px;font-size:26px;color:#222;">Ils nous ont fait confiance</h2>
    <div style="display:inline-flex;align-items:center;gap:8px;color:#222;font-size:16px;">__GLOGO22__ <strong>__NOTE__</strong> <span style="display:inline-flex;gap:1px;">__STARS16__</span> <span style="color:#666;">sur __TOTAL__ avis Google</span></div>
  </div>
  <div style="position:relative;">
    <button type="button" id="li40-car-prev" aria-label="Avis précédents" style="position:absolute;left:-16px;top:50%;transform:translateY(-50%);z-index:2;width:38px;height:38px;border-radius:50%;border:0;background:#3c8d2f;color:#fff;font-size:22px;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.25);">&#8249;</button>
    <div id="li40-car-track" style="display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;padding:6px 26px 14px;scroll-padding:0 26px;scrollbar-width:none;"></div>
    <button type="button" id="li40-car-next" aria-label="Avis suivants" style="position:absolute;right:-16px;top:50%;transform:translateY(-50%);z-index:2;width:38px;height:38px;border-radius:50%;border:0;background:#3c8d2f;color:#fff;font-size:22px;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.25);">&#8250;</button>
  </div>
  <div style="display:flex;justify-content:center;align-items:center;gap:22px;flex-wrap:wrap;margin-top:10px;"><a href="__GURL__" target="_blank" rel="noopener" style="color:#3c8d2f;font-weight:700;text-decoration:none;">Voir tous nos avis sur Google</a><a href="__WURL__" target="_blank" rel="noopener" style="background:#3c8d2f;color:#fff;text-decoration:none;font-weight:700;font-size:15px;border-radius:6px;padding:10px 20px;">Laissez-nous un avis</a></div>
  <style>#li40-car-track::-webkit-scrollbar{display:none}#li40-car-track>div{scroll-snap-align:start;box-sizing:border-box}</style>
</section>
<script>
(function(){
var R=__DATA__;
var STAR='__STARSVG16__';
var G='__GLOGO18__';
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
var tr=document.getElementById('li40-car-track');
tr.innerHTML=R.map(function(t){
  return '<div style="background:#fff;border:1px solid #e4e4e4;border-radius:12px;padding:18px;box-shadow:0 2px 8px rgba(0,0,0,.06);display:flex;flex-direction:column;"><div style="display:flex;gap:1px;margin-bottom:10px;">'+STAR+STAR+STAR+STAR+STAR+'</div><div style="font-size:15px;line-height:1.55;color:#222;flex:1;">'+esc(t).split(' \u00b6 ').join('<br>')+'</div><div style="margin-top:12px;">'+G+'</div></div>';
}).join('');
function perView(){var w=window.innerWidth;return w<=560?1:(w<=820?2:3);}
function size(){var n=perView();var cw=(tr.clientWidth-52-16*(n-1))/n;[].forEach.call(tr.children,function(c){c.style.flex='0 0 '+cw+'px';c.style.width=cw+'px';});}
size();window.addEventListener('resize',size);
function stepW(){var c=tr.children[0];return c?c.getBoundingClientRect().width+16:300;}
document.getElementById('li40-car-prev').addEventListener('click',function(){tr.scrollBy({left:-stepW()});});
document.getElementById('li40-car-next').addEventListener('click',function(){tr.scrollBy({left:stepW()});});
})();
</script>
'''

def fill(tpl, data):
    out = tpl
    out = out.replace("__DATA__", json.dumps(data, ensure_ascii=False))
    out = out.replace("__STARSVG16__", STAR.replace("{s}", "16").replace("'", "&#39;"))
    for s in (24, 26, 22, 18):
        out = out.replace("__GLOGO%d__" % s, GLOGO.replace("{s}", str(s)))
    for s in (16, 18, 20):
        out = out.replace("__STARS%d__" % s, stars(s))
    out = out.replace("__NOTE__", NOTE).replace("__TOTAL__", str(TOTAL)).replace("__GURL__", GURL).replace("__WURL__", WURL)
    return out

outdir = pathlib.Path("/mnt/user-data/outputs")
outdir.mkdir(parents=True, exist_ok=True)
(outdir / "avis-google-badge-landes-immo-40.html").write_text(fill(BADGE, ALL), encoding="utf-8")
(outdir / "avis-google-carrousel-estimateur-landes-immo-40.html").write_text(fill(CAROUSEL, CAR), encoding="utf-8")
print(len(ALL), len(CAR), GURL)
