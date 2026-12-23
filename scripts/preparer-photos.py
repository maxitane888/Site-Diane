"""Prepare les photos du site (a lancer une seule fois, depuis la racine du projet).

- prend les versions "fond creme" de _sources/fonds-gemini
- harmonise legerement la teinte (le fond est ramene vers le meme creme)
- ecrit src/assets/creations/NN-slug.jpg + une fiche src/content/creations/NN-slug.md
- prepare le portrait src/assets/diane.jpg
"""
import os, json
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_sources", "fonds-gemini")
OUT_IMG = os.path.join(ROOT, "src", "assets", "creations")
OUT_MD = os.path.join(ROOT, "src", "content", "creations")
TARGET = (243, 238, 230)  # #F3EEE6

# (fichier source, slug, titre, categorie, composition du haut vers le bas) -- PROVISOIRE
CREATIONS = [
    ("027C9D4C-BEB2-4B53-8716-AE5CB2A82575", "fraisier", "Fraisier", "Entremets",
     ["Fraises fraîches", "Nappage miroir fraise", "Crème mousseline vanille", "Fraises en coupe", "Biscuit joconde"]),
    ("0B329795-81F8-4567-9233-48798F79E5D2", "ourson", "L'ourson", "Trompe-l'œil & assiettes",
     ["Cœur glaçage framboise", "Coque chocolat blanc", "Mousse vanille", "Insert fruits rouges", "Sablé breton"]),
    ("14CFE837-158F-41DF-B668-58B8349BD06B", "eclair-praline-noisette", "Éclair praliné noisette", "Petits gâteaux",
     ["Feuille d'or", "Palets crème noisette, cœur praliné", "Pointes de chantilly vanille", "Enrobage chocolat lait et noisettes", "Crème pralinée", "Pâte à choux"]),
    ("239BA4ED-F26E-4BA9-B6A3-D7DD2FD00DBC", "saint-honore", "Saint-Honoré", "Entremets",
     ["Feuille d'or", "Chantilly vanille à la douille Saint-Honoré", "Choux caramélisés", "Crème diplomate vanille", "Pâte feuilletée"]),
    ("25E5B41C-A8A0-4A1E-8018-600C17CD186C", "pommes", "Les pommes", "Trompe-l'œil & assiettes",
     ["Queue en chocolat", "Velours jaune", "Mousse pomme verte", "Insert compotée de pommes", "Biscuit"]),
    ("2E091CD8-EAE8-4797-A64D-4868ECF1C896", "tarte-nectarine-framboise", "Tarte nectarine framboise", "Tartes",
     ["Pétales de bleuet", "Framboises fraîches", "Rosace de nectarines", "Crème d'amande", "Pâte sucrée"]),
    ("33F9095F-E3DB-4CF3-94A5-8C35C07CC443", "tartelettes-fleur", "Tartelettes fleur", "Petits gâteaux",
     ["Pétales de bleuet", "Cœur mangue-passion", "Ganache montée vanille", "Sablé breton"]),
    ("450EA33B-E1E7-4671-8D66-E317E723EFA4", "barres-abricot-vanille", "Barres abricot vanille", "Petits gâteaux",
     ["Pétales de bleuet", "Pointes de ganache montée vanille", "Glaçage miroir abricot", "Mousse abricot", "Biscuit coco"]),
    ("458AFA0D-B765-4978-B9DF-9572EB6C18EF", "tarte-framboises", "Tarte aux framboises", "Tartes",
     ["Framboises fraîches", "Crème d'amande", "Pâte sucrée"]),
    ("469B79A6-CFFC-46AA-A961-F8CAB943DFDC", "galette-des-rois", "Galette des rois", "Tartes",
     ["Dorure et rayures", "Feuilletage", "Frangipane", "Feuilletage"]),
    ("596B1026-703C-4821-9302-97553C4A5838", "entremets-fruits-rouges", "Entremets fruits rouges", "Entremets",
     ["Framboises, myrtilles et dômes vanille", "Velours framboise", "Mousse fruits rouges", "Insert framboise", "Biscuit"]),
    ("62383FF6-DBD1-4183-BCC2-B0A23DD38300", "tarte-chocolat-vanille", "Tarte chocolat vanille", "Tartes",
     ["Dôme praliné, feuille d'or", "Pétales de ganache montée vanille", "Glaçage chocolat", "Ganache chocolat", "Pâte sucrée cacao"]),
    ("755A301E-A312-4384-9F77-232C5933A0B0", "tarte-pistache", "Tarte pistache", "Tartes",
     ["Pistaches concassées", "Ganache montée pistache", "Cœur praliné pistache", "Pâte sucrée"]),
    ("76EDCF41-8BD3-4E10-9BFB-2A0FDEAA2CC0", "tarte-abricot-framboise", "Tarte abricot framboise", "Tartes",
     ["Pétales de bleuet", "Abricots rôtis et framboises en spirale", "Crème d'amande", "Pâte sucrée"]),
    ("86848AFF-720E-4274-9ABA-3DB3C3F3F83F", "charlotte-kiwi", "Charlotte kiwi", "Entremets",
     ["Kiwis frais", "Pointes de chantilly", "Bavaroise kiwi", "Biscuits cuillère"]),
    ("87EDC0D0-F77D-4949-B80D-6278C5C4ADC5", "etoile-framboise", "Étoile framboise", "Entremets",
     ["Glaçage miroir framboise", "Mousse framboise", "Insert coulis framboise", "Biscuit"]),
    ("9D4EB0A0-5978-40F3-9697-DC52C08DBF77", "buche-framboise-pistache", "Bûche framboise pistache", "Entremets",
     ["Pistaches et framboises", "Velours rouge", "Mousse framboise", "Insert crémeux pistache", "Biscuit"]),
    ("C3C5A167-7FF4-455C-BED1-C3B800BDFD25", "tartelettes-chocolat-caramel", "Tartelettes chocolat caramel", "Petits gâteaux",
     ["Cacahuètes caramélisées", "Ganache montée chocolat au lait", "Caramel", "Sablé cacao"]),
    ("D3BEB811-FB75-4D1B-8522-AE228C57266A", "tarte-fraises", "Tarte aux fraises", "Tartes",
     ["Pétales de bleuet", "Fraises en rosace", "Couronne de chantilly", "Crème pâtissière vanille", "Pâte sucrée"]),
    ("E22608AC-271B-4546-95FE-837512DC57F8", "tarte-pecan-caramel", "Tarte pécan caramel", "Tartes",
     ["Noix de pécan et amandes caramélisées", "Pointes de chantilly vanille", "Appareil pécan", "Pâte sucrée"]),
    ("EF839C28-20D2-4696-9BC6-8176B4EE60A0", "entremets-abricot-coco", "Entremets abricot coco", "Entremets",
     ["Pétales de bleuet", "Glaçage abricot", "Perles de chantilly", "Mousse coco", "Insert abricot", "Biscuit"]),
    ("F16A1AC9-BDF4-452B-89A6-C95983636980", "fleurs-meringuees", "Fleurs meringuées", "Petits gâteaux",
     ["Framboise", "Fraises en pétales", "Meringue vanille, rose et citron"]),
    ("F3CA540A-8989-4A68-8BCF-8D21FF3AA1EA", "assiette-passion", "Dessert à l'assiette passion", "Trompe-l'œil & assiettes",
     ["Graines de passion", "Crémeux passion", "Meringues", "Sablé"]),
]

def harmonise(im):
    im = im.convert("RGB")
    w, h = im.size
    b = int(min(w, h) * 0.04)
    px = []
    for box in [(0, 0, w, b), (0, h - b, w, h), (0, 0, b, h), (w - b, 0, w, h)]:
        px += list(im.crop(box).resize((32, 32)).getdata())
    mean = [sum(p[i] for p in px) / len(px) for i in range(3)]
    gains = [max(0.9, min(1.12, TARGET[i] / max(mean[i], 1))) for i in range(3)]
    gains = [1 + (g - 1) * 0.8 for g in gains]
    return Image.merge("RGB", [ch.point(lambda v, g=g: min(255, int(v * g))) for ch, g in zip(im.split(), gains)])

os.makedirs(OUT_IMG, exist_ok=True); os.makedirs(OUT_MD, exist_ok=True)
n = len(CREATIONS)
for i, (src, slug, titre, cat, couches) in enumerate(CREATIONS, 1):
    name = f"{i:02d}-{slug}"
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, src + ".jpg")))
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    harmonise(im).save(os.path.join(OUT_IMG, name + ".jpg"), quality=92)
    lines = ["---", f"titre: {json.dumps(titre, ensure_ascii=False)}", f"categorie: {json.dumps(cat, ensure_ascii=False)}",
             f"photo: ../../assets/creations/{name}.jpg", "composition:"]
    lines += [f"  - {json.dumps(c, ensure_ascii=False)}" for c in couches]
    lines += [f"ordre: {i}", "provisoire: true", "---", ""]
    with open(os.path.join(OUT_MD, name + ".md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

p = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, "_sources", "diane-portrait.jpg"))).convert("RGB")
p.thumbnail((1400, 1400)); p.save(os.path.join(ROOT, "src", "assets", "diane.jpg"), quality=90)
print("ok", n)
