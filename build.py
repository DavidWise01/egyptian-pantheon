#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build THE EGYPTIAN PANTHEON (NTR) — the gods of ancient Egypt (the netjeru), catalogued
into UD0 as a mythology-world. Standing template: THE ARC (predynastic Nile -> the Ennead ->
the Osiris myth -> Akhenaten's heresy -> the interpretatio & the close) · THE INTERPRETATIO
(the deep-dive the user asked for: how Greeks & Romans mapped Egypt's gods to their own —
Zeus-Ammon, Osiris=Dionysus, Thoth=Hermes Trismegistus, the syncretic Serapis) · REAL OR
FLUFF (animal-worship, Set-as-Satan, the Orion/alien claims, Akhenaten=Moses, the pharaoh's
curse, and an honest caveat on the analogs themselves) · THE MESSAGE, plus a 34-god roster by
emergence-nature, EACH carrying its Greek/Roman analog. Styled to the medium: kohl-black tomb,
gold, lapis, turquoise, and Set-red."""
import os, html, base64, io, json, sys
sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\Davids files\noesis-kernel")
import noesis
from PIL import Image

AX = "NTR"
REC = {
 "name": "THE EGYPTIAN PANTHEON", "axiom": AX,
 "position": "the netjeru — the gods of ancient Egypt · c. 3100 BCE – 4th c. CE · catalogued into UD0",
 "origin": "three thousand years of Egyptian religion, from the predynastic Nile through Heliopolis, Thebes, and Ptolemaic Alexandria",
 "mechanism": "Crystallized from one of humanity's longest-living theologies: a cosmos parsed into divine forces — sun, sky, earth, order, death, chaos, love — each given a face, an animal, and a city, and later equated by the Greeks and Romans with their own gods.",
 "crystallization": "Because the Egyptian gods are not a crowd of idols but a single cosmos broken into functions — and the interpretatio graeca proved those functions are universal: Ra could be Helios, Thoth could be Hermes, Isis could be everyone's mother.",
 "nature": "The Egyptian pantheon — the Ennead and the makers, the sun and the Nile, the Duat and the scales, chaos and war — each god rendered with its Greek and Roman analog.",
 "conductor": "ROOT0 (catalogued into UD0 · Universe David 0)",
 "inputs": "Heliopolitan Ennead; the Pyramid & Coffin Texts and the Book of the Dead; Herodotus (Histories II); Plutarch (De Iside et Osiride); Plato (Timaeus); Ptolemaic & Roman syncretism",
 "witness": "A theology that lasted three millennia and then, instead of dying, translated itself — its gods walking under Greek and Roman names from the Nile to London.",
 "role": "a UD0 mythology-world",
 "seal": "One cosmos, many faces — sun and order and death and chaos — and a translation so true that Ra became Helios, Thoth became Hermes, and Isis became the mother of the whole Mediterranean.",
 "source": "The Egyptian pantheon, catalogued by ROOT0",
}

# nature → (colour, gloss) — tuned to Egyptian myth
NATURES = {
 "natural":   ("#4a9d9c", "the cosmos embodied — the sun, sky, earth, air, and the Nile; the gods that ARE the world"),
 "ethereal":  ("#2f6fb0", "order and the hidden — wisdom, magic, truth (Ma'at), creation by the word, the unseen"),
 "spiritual": ("#c9a227", "death and the soul — the Duat, resurrection, motherhood, love, and the guardians of the dead"),
 "electrical":("#c0392b", "force and chaos — storm, war, plague, the desert, and the serpent of disorder"),
}

ARC_OVERALL = ("Egyptian religion ran for roughly three thousand years — longer than the gap between us and the pyramids it "
  "began with. It started as local gods of the Nile's villages, was organised at Heliopolis into the Ennead (a family of "
  "nine descending from the self-created Atum), deepened into the moral cosmos of the Osiris myth and the goddess Ma'at, "
  "rose with Thebes' hidden god Amun, briefly convulsed under Akhenaten's one-god Aten, and finally — instead of dying — "
  "was translated: Greeks and Romans recognised their own gods in Egypt's and gave them new names, until the cult of Isis "
  "had temples from the Nile to Roman London and the last hieroglyph was carved at Philae in 394 CE.")

ARC = [
 ("I · the Nile & the first gods", "Nun, the nomes, the cosmos born",
  "Before kings, each town along the Nile had its own god. Out of Nun — the dark formless water — the sun first rose on the primeval mound, and creation began. The earliest theology is local and watery: the river is life, the desert is death, and the gods are the forces that decide which one you get."),
 ("II · the Ennead & the pyramid age", "Heliopolis · Ra · the divine king",
  "The priests of Heliopolis organised the chaos into the Ennead — Atum begets Shu and Tefnut, who beget Geb (earth) and Nut (sky), who beget Osiris, Isis, Set, and Nephthys. The sun-god Ra rules, and pharaoh is his living son. The Pyramid Texts (the oldest religious writing on Earth) carve the king's ascent into the stars."),
 ("III · the Osiris myth & Ma'at", "death, resurrection, the scales",
  "Set murders his brother Osiris; Isis revives him long enough to conceive Horus, who avenges his father and takes the throne; Osiris becomes king of the dead. From this comes the moral cosmos: at death your heart is weighed against the feather of Ma'at — truth and order — and a balanced life earns the afterlife. Egypt invents judgment."),
 ("IV · Amun, Akhenaten & the heresy", "Thebes rises · the one disk · the restoration",
  "Thebes' hidden god Amun fuses with Ra into Amun-Ra, king of gods. Then, c. 1350 BCE, Akhenaten abolishes the pantheon for a single god — the Aten, the sun-disk — in history's first near-monotheism. It does not survive him: his successors (including Tutankhamun) erase the heresy and restore the old gods."),
 ("V · the interpretatio & the close", "Greeks name the gods · Serapis · Isis to Rome",
  "Greeks and Romans, ruling Egypt, recognise their own gods in hers — Amun is Zeus, Osiris is Dionysus, Thoth is Hermes. The Ptolemies invent Serapis to fuse the two worlds, and the cult of Isis spreads across the whole empire. When Christianity closes the temples, the gods don't vanish so much as change costume — and the last hieroglyphs are cut at Philae in 394 CE."),
]

# THE INTERPRETATIO — the deep-dive (the Greek/Roman analog mapping the user asked for)
INTERP = [
 ("Amun ⇄ Zeus / Jupiter", "the king of the gods", "#c9a227",
  "The strongest equation. Herodotus (II.42) flatly calls Amun ‘Zeus,’ and the famous oracle of ‘Ammon’ at the Siwa oasis was Greek pilgrimage ground — Alexander rode there to be hailed son of Zeus-Ammon, and Greek coins show Zeus with Amun's curling ram-horns."),
 ("Osiris ⇄ Dionysus (& Hades) / Bacchus (& Pluto)", "the god who dies and reigns over the dead", "#c9a227",
  "Herodotus (II.144) and Plutarch both equate Osiris with Dionysus — a god who is killed, mourned, and returns, tied to wine, fertility, and mystery rites — while as lord of the Duat he doubles as Hades/Pluto. One Egyptian god, two Greek ones, because no single Greek god both dies and rules the dead."),
 ("Isis ⇄ Demeter / Ceres → ‘the myriad-named’", "the great mother", "#c9a227",
  "Herodotus (II.59) calls Isis ‘Demeter,’ the grieving mother-goddess. But the Isis cult kept growing until she absorbed Aphrodite, Hera, and Persephone too — Apuleius has her declare she is the one goddess ‘whom the whole world worships under many names.’ Her mysteries rivalled early Christianity."),
 ("Thoth ⇄ Hermes / Mercury — ‘Trismegistus’", "the scribe of the gods", "#2f6fb0",
  "Thoth — writing, wisdom, the moon, magic — became Hermes, and specifically ‘Hermes Trismegistus,’ thrice-great. The whole European tradition of Hermeticism, alchemy, and the occult descends from this one equation: a Greek name laid over an Egyptian god of the written word."),
 ("Horus ⇄ Apollo", "the falcon sun-prince of kingship", "#c0392b",
  "Herodotus (II.144) names Horus ‘Apollo’ — the radiant young god, son of the great one, lord of light and order. Both are falcon/sun-tied youths who embody legitimate rule; Horus is the living pharaoh as Apollo is the ideal of the bright, ordered prince."),
 ("Set ⇄ Typhon", "chaos, storm, the desert", "#c0392b",
  "Plutarch explicitly maps Set onto Typhon — the monstrous, storm-breathing enemy of the gods. It's a real match of function (the principle of violent disorder) but also the moment Set's late demonisation gets locked in for the Western reader."),
 ("Ptah ⇄ Hephaestus / Vulcan", "the craftsman who makes the world", "#2f6fb0",
  "Herodotus (II.99) equates Ptah with Hephaestus — the creator-by-craft of Memphis, patron of artisans, who in Memphite theology thinks and speaks the world into being. The Greek temple of ‘Hephaestus’ at Memphis was Ptah's."),
 ("Neith ⇄ Athena / Minerva", "warrior, weaver, wisdom", "#2f6fb0",
  "Plato's Timaeus says the goddess of Sais ‘in the Greek tongue is Athena,’ and that Sais and Athens were sister-cities under her. Neith — ancient, armed, a weaver and a creator — is the clearest Athena match in the pantheon."),
 ("Bastet ⇄ Artemis / Diana", "the protector, fierce and free", "#c0392b",
  "Herodotus (II.137,156) equates the cat-goddess of Bubastis with Artemis — the huntress, protector of women and the wild, both tender and dangerous. Bastet's great festival was one of Egypt's wildest, which fit Artemis's untamed edge."),
 ("Geb & Nut ⇄ Kronos & Rhea / Saturn & Ops · and Serapis, the made god", "genealogy & the fusion", "#4a9d9c",
  "Plutarch slots the Ennead into Greek genealogy: Geb (earth) is Kronos and Nut (sky) is Rhea, the parents of the gods. And where no analog fit, the Ptolemies simply built one — Serapis, a deliberate fusion of Osiris, the Apis bull, Zeus, Hades, and Dionysus, designed so Greek and Egyptian could kneel at the same altar. The interpretatio, made into a single god."),
 ("The caveat — the maps are lossy", "honest about the method", "#b9a880",
  "These equations are useful, not exact. They match a god's FUNCTION (death-and-rebirth, kingship, wisdom), not its identity — which is why Osiris needs two Greek gods, Isis swallows half a dozen, and Atum, Aten, Khnum, Taweret, and Bes get no clean analog at all. The interpretatio is a translation, and like every translation it loses the native grammar even as it carries the meaning across."),
]

REALFLUFF = [
 ("‘The Egyptians worshipped animals’", "MISLEADING", "they didn't worship the cat or the ibis as such — the animal was a visible manifestation of a cosmic force (a single sacred Apis bull embodied Ptah's ka; the falcon shows Horus's sky-nature). It's symbolic theology, not zoolatry — closer to an icon than an idol"),
 ("‘Set is the Egyptian Satan’", "LATE DISTORTION", "for most of Egyptian history Set was a legitimate, even royal god — defender of Ra's sun-barque against the chaos-serpent Apep, patron of the Ramesside kings. He was only demonised late (Third Intermediate & Greco-Roman periods). The real ‘evil’ was Apep, uncreated chaos, who was never a god"),
 ("‘The pyramids map Orion / the gods came from Sirius’", "PSEUDOARCHAEOLOGY", "the Giza-Orion ‘correlation’ (Bauval) and ancient-aliens claims are not supported. What IS real is the symbolism: the Egyptians genuinely identified Osiris with the constellation Orion (Sah) and Isis with Sirius (Sopdet), whose rising marked the Nile flood — real astronomy, no aliens"),
 ("‘Akhenaten invented monotheism / was Moses’", "PARTLY / CONTESTED", "Atenism was a real, radical near-monotheism — that much is true. But Freud's ‘Akhenaten = Moses’ thesis is speculation, not history; direct influence on Hebrew monotheism is unproven. The striking parallel between the Great Hymn to the Aten and Psalm 104 is real but hotly debated"),
 ("‘The curse of the pharaohs killed Carter's team’", "FLUFF", "a 1920s press invention after Lord Carnarvon died of an infected mosquito bite. There was no curse inscribed in Tutankhamun's tomb; the team's death-rate was statistically ordinary. (Tomb mould like Aspergillus can sicken people — but that's biology, not a hex)"),
 ("‘The Greek/Roman analogs are exact equivalents’", "LOOSE — BY DESIGN", "the interpretatio matches function, not identity: Osiris ≈ Dionysus AND Hades at once; Isis absorbed Demeter, Aphrodite, and Hera; Thoth=Hermes birthed all of Hermeticism. A real and ancient practice, genuinely illuminating — but a translation, never a one-to-one identity"),
 ("‘Isis-worship was just a local Egyptian cult’", "TRUE — AND FAR BIGGER", "the cult of Isis became a pan-Mediterranean mystery religion and a serious rival to early Christianity, with temples from Egypt to Pompeii to Roman London (Londinium). She outlived the pharaohs by centuries under Greek and Roman names"),
]
REALFLUFF_VERDICT = ("Bottom line: the lurid modern myths are mostly fluff or late distortion — Egypt did not ‘worship animals,’ "
  "Set was not Satan (Apep was the real horror, and never a god), the pyramids are not a star-map for aliens, and the "
  "pharaoh's curse was sold by newspapers. The genuine marvels need no embellishing: a theology that ran three thousand "
  "years; the first weighing of a human heart against truth; Akhenaten's real and astonishing one-god heresy; and the "
  "<i>interpretatio</i> — the ancient discovery that a Greek, a Roman, and an Egyptian were, under three sets of names, "
  "praying to the same handful of forces. The analogs are loose by nature, but that looseness is the point: they are "
  "translations, and they carried Egypt's gods alive out of Egypt.")

MESSAGE = ("The deepest thing about the Egyptian pantheon is that it was never really a crowd. Strip the animal heads and the "
  "hundreds of local names and you find one cosmos parsed into a few enduring forces: the sun that returns each dawn (Ra), "
  "the order that holds it all together (Ma'at), the death that must be passed through and the love that survives it "
  "(Osiris and Isis), and the chaos that forever pushes back (Set and Apep). Egypt's genius was to give each force a face, "
  "a beast, and a city — and then to keep the books for three thousand years. And when the Greeks and Romans arrived, they "
  "didn't find foreign demons; they found their own gods wearing different masks, and said so. Amun was Zeus. Thoth was "
  "Hermes. Isis was the mother of everyone. That is the quiet revelation under the gold leaf: humanity keeps naming the "
  "same gods. The interpretatio is the proof — an ancient, working translation table for the divine, showing that the "
  "river-people of the Nile and the city-people of the Aegean had, all along, been looking up at the same few powers.")
MESSAGE_SEAL = "One cosmos, a handful of forces, three thousand years of names — and a translation true enough that Ra is Helios, Thoth is Hermes, and Isis is the mother of the whole Mediterranean."

# ---- ACI complement ----
def carbon_tiff_bytes(rec):
    png = noesis.sigil_png(rec, "carbon", size=512)
    buf = io.BytesIO(); Image.open(io.BytesIO(png)).save(buf, "TIFF", compression="tiff_lzw")
    return buf.getvalue()
def write_aci(rec, out_dir, slug, agent_md=None):
    os.makedirs(out_dir, exist_ok=True)
    f = {"attribute":f"{slug}.attribute","agent":f"{slug}.agent","spun":f"{slug}.spun","moniker":f"{slug}.moniker",
         "carbon":f"{slug}.carbon.tiff","silicon":f"{slug}.silicon.png","1099":f"{slug}.1099"}
    tok = noesis.mythos_token(rec); w = noesis.five_w(rec)
    open(os.path.join(out_dir,f["attribute"]),"w",encoding="utf-8").write(noesis.attribute_text(rec,tok,w))
    open(os.path.join(out_dir,f["agent"]),"w",encoding="utf-8").write(agent_md or noesis.agent_text(rec,tok,w,f))
    open(os.path.join(out_dir,f["spun"]),"w",encoding="utf-8").write(noesis.spun_text(rec,tok,w,rec.get("axiom",AX)))
    open(os.path.join(out_dir,f["moniker"]),"w",encoding="utf-8").write(noesis.moniker_text(rec,tok,w,rec.get("axiom",AX)))
    open(os.path.join(out_dir,f["1099"]),"w",encoding="utf-8").write(noesis.credit_1099_text(rec,tok,w,rec.get("axiom",AX)))
    open(os.path.join(out_dir,f["carbon"]),"wb").write(carbon_tiff_bytes(rec))
    open(os.path.join(out_dir,f["silicon"]),"wb").write(noesis.sigil_png(rec,"silicon",512))
    return {"slug":slug,"name":rec["name"],"moniker":tok["moniker"],"seal_sha256":noesis.seal_sha256(rec,tok),
            "architect":noesis.ARCHITECT,"instance":noesis.INSTANCE,"license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION}
def png_uri(rec, variant, size=300):
    return "data:image/png;base64," + base64.b64encode(noesis.sigil_png(rec, variant, size=size)).decode("ascii")

def E(slug,name,cls,group,em,who,what,why,how,where,seal,greek="—",roman="—",interp=""):
    return dict(slug=slug,name=name,cls=cls,group=group,emergence=em,who=who,what=what,why=why,how=how,
                where=where,seal=seal,greek=greek,roman=roman,interp=interp)

ROSTER = [
 # ───────────────── THE ENNEAD · the Heliopolitan Nine ─────────────────
 E("atum","Atum","the self-created · the all and the nothing","ennead","ethereal",
   "Atum, the first god — the one who made himself out of Nun, the formless water, and from whom the Ennead descends.",
   "The primeval completeness (his name means both ‘the All’ and ‘the not-yet’); the evening sun, the source-point of creation at Heliopolis.",
   "Because every creation myth needs a first cause that causes itself — Atum is Egypt's self-arising point of origin.",
   "By rising alone on the first mound and bringing forth the first pair (Shu and Tefnut) from his own body.",
   "Heliopolis, at the beginning of the Ennead; the sun at dusk, sinking back to the source.",
   "I made myself from the dark water, and everything that is unfolded out of me — I am the All and the seed of it.",
   greek="—", roman="—", interp="the self-created source; the Greeks had no clean equal — closest is the abstract demiurge / primal Aion"),
 E("shu","Shu","air · the space between","ennead","natural",
   "Shu, god of air and sunlight — the firstborn of Atum, who holds the sky up off the earth.",
   "The dry air that fills the gap of the world; he stands between his children Geb and Nut, keeping earth and sky apart so life can exist between them.",
   "Because creation needs room — Shu is the breath of space that opens between ground and heaven.",
   "By standing with arms raised forever, lifting Nut (sky) above Geb (earth).",
   "The air of the whole world, and the gap he holds open in it.",
   "I am the breath between the ground and the stars — without me the sky would lie on the earth and nothing could live.",
   greek="Atlas (loosely)", roman="Atlas", interp="the air-god who holds the sky off the earth, as Atlas holds up the heavens"),
 E("tefnut","Tefnut","moisture · the dew and the rain","ennead","natural",
   "Tefnut, goddess of moisture — Shu's twin and consort, the wet to his dry.",
   "Dew, rain, and damp; with Shu she forms the first divine pair and the atmosphere of the living world.",
   "Because air alone is barren — Tefnut is the moisture that makes the breathable world a living one.",
   "By being exhaled or spat from Atum alongside Shu, the first differentiation of the All into two.",
   "The moisture of the air, at the dawn of the Ennead.",
   "I am the wet in the world's first breath — paired with the air, I make the difference between a desert and a life.",
   greek="—", roman="—", interp="moisture personified; the Greeks named no equivalent"),
 E("geb","Geb","the earth · the ground of the dead","ennead","natural",
   "Geb, god of the earth — son of Shu and Tefnut, father of Osiris, Isis, Set, and Nephthys.",
   "The land itself; his laughter is earthquakes, his body the soil, and the dead pass into him. Unusually, in Egypt the EARTH is male and the SKY female.",
   "Because the world needs a floor — Geb is the ground we stand on and are buried in.",
   "By lying beneath his wife Nut, separated from her by Shu, the two forming the vault of the world.",
   "Under everything; the earth, and the grave within it.",
   "I am the ground — kings are crowned on me and buried in me; my laughter shakes the land and the dead come home to me.",
   greek="Kronos", roman="Saturn", interp="Plutarch's genealogy: the earth-father of Osiris = Kronos, father of the gods"),
 E("nut","Nut","the sky · the swallower of the sun","ennead","natural",
   "Nut, goddess of the sky — Geb's wife, arched over the earth as the star-spangled heavens.",
   "The vault of the sky; each night she swallows the sun, which travels through her body to be reborn at dawn. She protects the dead, painted on the lids of coffins.",
   "Because the heavens must be held above the earth — Nut is the sky-mother who births the sun each morning.",
   "By arching her body over Geb, touching the earth only with fingers and toes, the stars across her belly.",
   "Overhead, from horizon to horizon; painted inside the coffin lid.",
   "I arch over the world and swallow the sun each dusk to give it birth again at dawn — I am the sky, and the dead sleep beneath me.",
   greek="Rhea", roman="Ops / Rhea", interp="Plutarch: the sky-mother of the gods = Rhea, mother of Zeus's generation"),
 E("osiris","Osiris","the murdered king · lord of the dead","ennead","spiritual",
   "Osiris, the dying-and-rising god — first a good king of Egypt, murdered by his brother Set, revived by Isis, and made ruler of the underworld.",
   "Death, resurrection, and the fertile Nile flood; the green-skinned king of the Duat who judges and welcomes the dead, and the model every dead Egyptian hoped to become.",
   "Because Egypt's whole hope of an afterlife hangs on him — his death and return are the promise that yours can be undone too.",
   "By being killed and dismembered by Set, reassembled and briefly revived by Isis, then enthroned over the dead.",
   "The Duat (the underworld); the constellation Orion (Sah); the Nile's green return.",
   "I was murdered and made whole, and now I am king of the dead — die well, and you may rise and reign as I do.",
   greek="Dionysus (& Hades)", roman="Bacchus (& Pluto)", interp="Herodotus & Plutarch: the god who dies and returns, AND the lord of the dead — two Greek gods for one"),
 E("isis","Isis","the great of magic · the myriad-named mother","ennead","spiritual",
   "Isis, the supreme goddess of magic and motherhood — wife of Osiris, mother of Horus, the great mourner and the great protector.",
   "Magic, healing, devotion, and queenship; she reassembles the murdered Osiris, hides and raises Horus, and outgrows Egypt entirely to become the mother-goddess of the whole Mediterranean.",
   "Because she is the active will of the myth — the one who refuses to let death be final and works the magic that undoes it.",
   "By her unmatched heka (magic), her cunning, and a love fierce enough to reverse death itself.",
   "Everywhere her cult reached — from the Nile to Pompeii to Roman London; the star Sirius (Sopdet).",
   "I gathered my murdered husband and raised my hidden son against a king who wanted us dead — there is no magic stronger than a mother who will not surrender.",
   greek="Demeter", roman="Ceres", interp="Herodotus: the grieving mother-goddess; her cult later absorbed Aphrodite, Hera & Persephone — ‘she of the myriad names’"),
 E("set","Set","chaos · storm · the red desert","ennead","electrical",
   "Set, god of chaos, storms, the desert, and violence — the brother who murders Osiris, and the necessary disorder of the world.",
   "The storm and the barren red land; the murderer in the Osiris myth — yet also, for most of Egyptian history, the legitimate defender of Ra's sun-barque against the chaos-serpent Apep.",
   "Because order means nothing without a force that pushes against it — Set is the disorder the cosmos is defined against, and the strength that fights worse chaos.",
   "By murdering Osiris out of envy, by his desert storms — and by standing on the solar barque to spear Apep each night.",
   "The red desert, the storm, the prow of Ra's night-boat; later, demonised, the margins.",
   "I killed my brother and I guard the sun's boat — I am the chaos you fear and the strength that holds back a worse one; do not mistake me for the true darkness.",
   greek="Typhon", roman="Typhon", interp="Plutarch explicitly: the storm-breathing monster of disorder — also where Set's late ‘demon’ reputation got fixed for the West"),
 E("nephthys","Nephthys","the mourner · the edge of the grave","ennead","spiritual",
   "Nephthys, goddess of mourning, night, and the threshold of death — sister of Isis, nominal wife of Set, but loyal to Osiris.",
   "Lamentation and protection of the dead; with Isis she is one of the two great mourners who weep over and guard every body, stationed at the head of the coffin.",
   "Because grief itself is sacred work — Nephthys is the divine mourner who makes sure the dead are wept for and watched.",
   "By keening beside her sister over the dead, and shielding the deceased through the dangerous night.",
   "At the head of the bier; the dusk and the grave's edge; the barren margins.",
   "I am the one who weeps and keeps watch — every body that goes into the dark is mourned and guarded by me at its head.",
   greek="—", roman="—", interp="Plutarch oddly paired her with Aphrodite/Nike; really the goddess of the grave's threshold, with no clean Greek equal"),

 # ───────────────── THE SUN & THE MAKERS ─────────────────
 E("ra","Ra","the sun · king of the gods","sun","natural",
   "Ra, the sun-god — the supreme deity for most of Egyptian history, who sails the sky by day and the underworld by night.",
   "The blazing midday sun and the source of life and kingship; pharaoh is ‘son of Ra,’ and the sun's daily voyage is the master-rhythm of the cosmos.",
   "Because the sun is the one fact no one can deny — Ra is the cosmos's heart, dying every dusk and reborn every dawn.",
   "By sailing his solar barque across the sky by day and through the twelve hours of the Duat (fighting Apep) by night.",
   "The sky by day, the underworld by night; Heliopolis, ‘the city of the sun.’",
   "I cross the sky each day and the underworld each night, and every dawn I am born again — I am the sun, and the world keeps my hours.",
   greek="Helios", roman="Sol", interp="the sun itself, king of the gods — the most natural of all the equations"),
 E("khepri","Khepri","the rising sun · the scarab","sun","natural",
   "Khepri, the dawn aspect of the sun — the scarab-beetle god who rolls the new sun up over the horizon.",
   "The morning sun and the principle of becoming (his name, kheper, means ‘to come into being’); modelled on the dung-beetle that rolls its ball and seems to self-create from it.",
   "Because the Egyptians saw resurrection in a beetle pushing a ball of dung from which new life crawls — Khepri is renewal made literal.",
   "By rolling the sun-disk up out of the night, as a scarab rolls its ball across the sand.",
   "The eastern horizon at dawn; the scarab amulet over every mummy's heart.",
   "I push the new sun up out of the dark each morning — I am becoming itself, the proof that what set will rise.",
   greek="Helios (dawn aspect)", roman="Sol Matutinus", interp="the rising sun — the morning face of Helios"),
 E("amun","Amun","the hidden one · king of the gods of Thebes","sun","ethereal",
   "Amun, ‘the Hidden One’ — the great god of Thebes who rose to supreme power and fused with Ra as Amun-Ra.",
   "The unseen creative power behind all things; invisible like the wind, he became the imperial king of the gods in the New Kingdom and the god of the Siwa oracle.",
   "Because Egypt's mightiest god was, fittingly, the one you cannot see — the hidden breath that moves everything.",
   "By being everywhere and invisible, and by absorbing the sun-god to rule as Amun-Ra over the empire.",
   "Thebes (Karnak, the largest temple ever built); the Siwa oasis oracle.",
   "You cannot see me, only what I move — I am the hidden one, the wind that is also the king of the gods.",
   greek="Zeus", roman="Jupiter", interp="Zeus-Ammon; the Siwa oracle Alexander rode to; Herodotus II.42 — the strongest of all the equations"),
 E("aten","Aten","the sole disk · the heretic's one god","sun","ethereal",
   "The Aten, the sun-disk itself — elevated by Akhenaten (c. 1350 BCE) into the single god of all creation.",
   "History's first sustained near-monotheism: not a sun-god with a face but the visible disk, the sole giver of life, worshipped to the exclusion of every other god.",
   "Because for one reign Egypt tried the most radical idea in its history — that there is only one god, and it is the light itself.",
   "By Akhenaten's decree: temples closed, the old gods' names chiselled out, a new capital built for the one disk.",
   "Akhetaten (Amarna), the heretic's purpose-built city; the open sky.",
   "I am the one disk and the only god — Akhenaten saw it, and Egypt could not bear it, and erased me when he died.",
   greek="—", roman="—", interp="Akhenaten's sole sun-disk; a sui generis near-monotheism the Greeks never met and could not equate"),
 E("ptah","Ptah","the craftsman · creator by word","sun","ethereal",
   "Ptah, the creator-god of Memphis — patron of craftsmen, who makes the world by conceiving it in the heart and speaking it with the tongue.",
   "Creation by thought and word (a strikingly abstract theology), and the divine patron of all artisans, architects, and sculptors.",
   "Because Memphis answered Heliopolis with a deeper idea — that the world was first thought, then spoken, into being.",
   "By the heart that conceives and the tongue that names; and by the hands of every craftsman who works in his image.",
   "Memphis, the old capital; the workshop and the building-site.",
   "I thought the world in my heart and spoke it with my tongue — and every maker who shapes a thing works as I do.",
   greek="Hephaestus", roman="Vulcan", interp="Herodotus II.99: the craftsman-creator of Memphis; the Greek ‘temple of Hephaestus’ there was his"),
 E("khnum","Khnum","the potter · shaper of bodies","sun","natural",
   "Khnum, the ram-headed god who shapes living bodies on his potter's wheel and guards the source of the Nile.",
   "The fashioning of life: he moulds each child (and its ka) from clay on his wheel, and controls the Nile's flood from its cavern at Elephantine.",
   "Because someone has to make the bodies — Khnum is the divine potter who throws each life on the wheel.",
   "By turning his potter's wheel to form children from Nile clay, and by releasing the inundation from the cataract.",
   "Elephantine, at the Nile's first cataract; the potter's wheel.",
   "I throw each body on my wheel from the river's own clay — every life begins as mud I shape and breathe into.",
   greek="—", roman="—", interp="the demiurge-craftsman who moulds bodies; no clean Greek equal (a maker, not an Olympian)"),
 E("neith","Neith","the weaver-warrior · the ancient creator","sun","ethereal",
   "Neith, one of the oldest goddesses — warrior, weaver, and creator, the great mother of Sais who is older than the gods she made.",
   "War (the bow and crossed arrows), weaving (she wove the world on her loom), and primeval creation; a goddess so ancient she predates the Ennead.",
   "Because Egypt's wisest, most martial goddess matched the Greeks' own — Plato's priests of Sais told Solon she WAS Athena.",
   "By her bow and arrows, her loom, and her word as a first creator who arbitrates even among the gods.",
   "Sais, in the Delta; the loom and the battlefield.",
   "I am older than the gods and I wove the world on my loom — armed and wise, the mother that Athens calls Athena.",
   greek="Athena", roman="Minerva", interp="Plato's Timaeus: the goddess of Sais ‘in Greek is Athena,’ and Sais & Athens were sisters"),
 E("hapi","Hapi","the inundation · the Nile flood","sun","natural",
   "Hapi, god of the Nile's annual flood — the blue-skinned, big-bellied bringer of the inundation that fed all of Egypt.",
   "The life-giving flood (not the river itself, but its yearly rising); depicted androgynous and fat with abundance, pouring fertility over the land.",
   "Because Egypt WAS the flood — no inundation, no harvest, no civilisation; Hapi is the single most important event of the year, deified.",
   "By the yearly rising of the Nile, swelling the fields with black silt; heralded by the star Sopdet (Sirius).",
   "The Nile in flood; the fertile black land (Kemet) it leaves behind.",
   "Each year I rise and drown the fields in black silt, and Egypt eats — I am the flood, and without me the desert wins.",
   greek="Neilos (the Nile personified)", roman="Nilus", interp="the inundation embodied — the river-god the Greeks called Neilos and the Romans Nilus"),

 # ───────────────── KINGSHIP, LOVE & HOME ─────────────────
 E("horus","Horus","the falcon · the living king","kingship","electrical",
   "Horus, the falcon-headed sky-god of kingship — son of Osiris and Isis, who avenges his father and wins the throne from Set.",
   "Kingship, the sky, and legitimate rule; every living pharaoh was the embodiment of Horus, and his right eye is the sun, his left the moon.",
   "Because Egypt's throne needed a divine warrant — Horus is the rightful heir who defeats chaos and rules, the template of the king.",
   "By contending with Set in trials and combat across eighty years of myth, and finally being judged the legitimate king.",
   "The sky; the throne of Egypt; the temple of Edfu.",
   "I avenged my murdered father and won the throne from chaos — the living king is me, and my eyes are the sun and the moon.",
   greek="Apollo", roman="Apollo", interp="Herodotus II.144: the radiant falcon sun-prince of kingship — Apollo, the bright ordered heir"),
 E("hathor","Hathor","love · joy · music · the cow of heaven","kingship","spiritual",
   "Hathor, goddess of love, beauty, music, dance, and joy — the smiling cow-goddess who is also, in fury, the lioness Eye of Ra.",
   "Pleasure and motherhood and drunkenness and celebration; the patroness of women, music, and the dead's joyful welcome — but with a terrifying destructive aspect (Sekhmet) underneath.",
   "Because a pantheon of judgment and chaos also needs joy — Hathor is delight itself, with just enough teeth to remind you she is a goddess.",
   "By music, drink, love, and dance; and (as the Eye of Ra) by a near-genocidal rage when humanity rebels.",
   "Dendera (her great temple); the sky as the cow; the welcome at the threshold of the dead.",
   "I am love and music and the wine of festivals — but I was also the lioness Ra sent to end mankind, so dance, and do not forget my other face.",
   greek="Aphrodite", roman="Venus", interp="love, beauty & music — the Greeks read the Dendera goddess as Aphrodite"),
 E("mut","Mut","the mother · queen of the gods","kingship","spiritual",
   "Mut, the great mother-goddess of Thebes — consort of Amun, queen of the gods, whose very name means ‘mother.’",
   "Divine queenship and motherhood; with Amun and their son Khonsu she forms the Theban triad, and she wears the double crown of all Egypt.",
   "Because the king of the gods needs a queen — Mut is the matriarch of the Theban pantheon, mother of the divine and the royal.",
   "By her crown, her vulture headdress, and her station at Amun's side as the mother of the god and the king.",
   "Thebes, her temple at Karnak beside Amun's; the queen's role in the divine family.",
   "I am the mother and the queen of the gods — beside the hidden king I hold the double crown, and the divine family is mine.",
   greek="Hera", roman="Juno", interp="the mother-queen, consort of Amun-Zeus — so, Hera/Juno, queen of the gods"),
 E("khonsu","Khonsu","the moon · the traveler · the healer","kingship","spiritual",
   "Khonsu, the moon-god of Thebes — son of Amun and Mut, ‘the wanderer’ who crosses the night sky and drives out sickness.",
   "The moon and its travels, healing, and protection; the youthful third member of the Theban triad, invoked to cure illness and ward off evil spirits.",
   "Because the night needs a light and the sick need a god — Khonsu is the moon's healing journey across the dark.",
   "By crossing the night sky each month, and by sending his healing power to drive out disease (famously, to a foreign princess).",
   "Thebes, his temple at Karnak; the moon's path through the night.",
   "I cross the night and measure the months, and I drive the sickness out of the suffering — the moon is my journey and my mercy.",
   greek="Heracles (loosely)", roman="Hercules", interp="the moon-traveler & healer; the Greeks sometimes tied the youthful wanderer to Heracles"),
 E("bastet","Bastet","the cat · protector of home and women","kingship","electrical",
   "Bastet, the cat-goddess of Bubastis — protector of the home, of women and children, of joy, and (in her older form) a lioness of war.",
   "Domestic protection, fertility, music, and festival; she began as a fierce lioness and softened into the beloved house-cat guardian, with the wildest festival in Egypt.",
   "Because the hearth needs a guardian with claws — Bastet is the tender protector who never quite stops being a predator.",
   "By guarding the home and the family, by her riotous Bubastis festival, and (as a lioness) by defending Ra.",
   "Bubastis, in the Delta; the doorway of every home; the great drunken festival.",
   "I purr on the hearth and I tear the throat of what threatens it — protector of the house, fierce enough to remember I was a lioness.",
   greek="Artemis", roman="Diana", interp="Herodotus II.137,156: the cat-goddess of Bubastis = Artemis, protector of women and the wild"),
 E("bes","Bes","the household guardian · the merry dwarf","kingship","spiritual",
   "Bes, the dwarf-god of the household — a grinning, grotesque protector of homes, mothers, and children, and a driver-off of evil.",
   "Protection of the family (especially childbirth and sleep), joy, music, and dance; an apotropaic god whose ugly face scares off demons and snakes.",
   "Because ordinary people needed a god in the house, not the temple — Bes is the cheerful folk-protector of daily life.",
   "By his fearsome grin and rattle that frighten away evil spirits, guarding beds, births, and babies.",
   "The bedroom, the birthing-room, the home; amulets and headrests of ordinary Egyptians.",
   "I am the ugly grin at your bedroom door — I frighten off the demons and the snakes so your children can sleep and be born safe.",
   greek="—", roman="—", interp="the dwarf household-guardian; apotropaic like a friendly satyr, but wholly his own"),
 E("taweret","Taweret","the hippo · protector of childbirth","kingship","spiritual",
   "Taweret, the hippopotamus-goddess of childbirth and fertility — a fierce maternal guardian of pregnant women and infants.",
   "Protection in pregnancy and labour; a composite of hippo, lion, and crocodile — terrifying by design, because she guards the most dangerous moment of a woman's life.",
   "Because childbirth was deadly, and the women who faced it needed a goddess as ferocious as the danger.",
   "By her fearsome composite form warding off the demons that threaten mother and child in labour.",
   "The birthing-room; amulets worn by pregnant women.",
   "I am a hippo, a lion, and a crocodile in one, because the hour of birth is that dangerous — and I stand over every laboring mother.",
   greek="—", roman="—", interp="the hippo guardian of childbirth; no Greek equal — a protector built from the things Egyptians feared most"),

 # ───────────────── THE DUAT · death, wisdom & the scales ─────────────────
 E("anubis","Anubis","the jackal · embalmer & guide of the dead","duat","spiritual",
   "Anubis, the jackal-headed god of embalming and the dead — guardian of the necropolis and guide of souls into the afterlife.",
   "Mummification, the protection of graves, and the leading of the dead; he invented embalming on Osiris's own body and oversees the weighing of the heart.",
   "Because someone must prepare the body and walk the soul into the dark — Anubis is the patient guide at the door of death.",
   "By embalming the dead (the priests wore his mask), guarding the tomb, and conducting souls to the scales.",
   "The necropolis, the embalming tent, the threshold of the Duat.",
   "I made the first mummy from my murdered lord, and I lead each soul by the hand into the dark — death has a guide, and it is me.",
   greek="Hermes (as Hermanubis)", roman="Mercury", interp="the psychopomp who leads souls — fused in the Greco-Roman age into ‘Hermanubis’"),
 E("thoth","Thoth","the ibis · scribe of the gods · the moon","duat","ethereal",
   "Thoth, the ibis-headed god of writing, wisdom, magic, and the moon — the scribe and arbiter of the gods.",
   "Knowledge, language, mathematics, time, and magic; he invented writing, records the verdict at the weighing of the heart, and mediates the gods' disputes.",
   "Because a civilisation built on writing deifies the written word — Thoth is literacy, reason, and the record itself.",
   "By his reed pen and palette, recording all things; by his wisdom in settling quarrels even between gods.",
   "The hall of judgment (recording the verdict); the moon; the house of scribes.",
   "I invented writing and I keep the record of everything, even the weighing of your heart — what is written by me is remembered forever.",
   greek="Hermes (Trismegistus)", roman="Mercury", interp="‘thrice-great Hermes’ — this one equation birthed all of European Hermeticism, alchemy & the occult"),
 E("maat","Ma'at","truth · order · the feather","duat","ethereal",
   "Ma'at, goddess and principle of truth, balance, justice, and cosmic order — the feather against which every heart is weighed.",
   "Not just a goddess but the order of the universe itself; pharaohs ruled to ‘uphold Ma'at,’ and at death the heart is balanced against her single ostrich feather.",
   "Because Egypt's deepest idea is that the cosmos is moral — Ma'at is the truth-order that holds chaos (isfet) at bay.",
   "By being the standard: kings govern by her, judges rule by her, and the dead are measured against her feather.",
   "The hall of two truths (the judgment); the throne (every just king upholds her); the whole ordered cosmos.",
   "I am truth and order, light as a feather and heavier than the world — your heart is weighed against me, and so is every king's reign.",
   greek="Themis / Dike", roman="Justitia / Veritas", interp="truth & divine order — the cosmic law the Greeks personified as Themis and Dike"),
 E("ammit","Ammit","the devourer · the second death","duat","electrical",
   "Ammit, ‘the Devourer of the Dead’ — the monster who eats the hearts of those who fail the weighing, ending them forever.",
   "Divine annihilation: part crocodile, part lion, part hippo (Egypt's three deadliest animals), she crouches by the scales and consumes any heart heavier than Ma'at's feather.",
   "Because judgment needs a real stake — Ammit is the second death, the oblivion that makes the weighing matter.",
   "By devouring the unbalanced heart at the scales, denying its owner the afterlife and any existence at all.",
   "Beside the scales in the hall of judgment, waiting.",
   "I crouch by the scales made of crocodile, lion, and hippo — fail the weighing and I eat your heart, and then you are not even dead; you are nothing.",
   greek="—", roman="—", interp="the devourer of guilty hearts; a function of judgment, not a god the Greeks named"),
 E("sokar","Sokar","the falcon of the necropolis · the silent land","duat","spiritual",
   "Sokar, the hawk-god of the Memphite necropolis — patron of the dead and of the craftsmen who equip them, later fused into Ptah-Sokar-Osiris.",
   "The realm of the dead and its workshops; an ancient funerary god of the ‘silent land,’ whose festival was among the oldest and most important in Egypt.",
   "Because the dead needed a god of their own ground — Sokar is the still, dark territory of the necropolis personified.",
   "By presiding over the Memphite cemetery and merging with Ptah (craft) and Osiris (resurrection) into one funerary god.",
   "The necropolis of Memphis; the deep, silent Duat; his ancient festival.",
   "I am the falcon over the silent land — the still ground where the dead lie and the dead's makers work; older than memory, I keep the necropolis.",
   greek="Hades (aspect)", roman="Pluto (aspect)", interp="the falcon of the necropolis; an underworld god, fused as Ptah-Sokar-Osiris"),
 E("serapis","Serapis","the made god · Greek and Egyptian fused","duat","spiritual",
   "Serapis, the deliberately invented god — created by Ptolemy I to fuse Greek and Egyptian worship into one deity both peoples could share.",
   "A designed syncretism: Osiris + the Apis bull (Oser-Apis) given a Greek face and the powers of Zeus, Hades, and Dionysus — fertility, the underworld, and healing, with a great cult at Alexandria.",
   "Because a Greek dynasty ruling Egypt needed a god for both nations — Serapis is the interpretatio not just observed but manufactured.",
   "By Ptolemaic decree and design, blending an Egyptian funerary god with Greek Olympian attributes into a single cult.",
   "Alexandria (the Serapeum); the Greco-Roman world that carried him alongside Isis.",
   "I was made, on purpose, to be a god a Greek and an Egyptian could share — Osiris and Apis and Zeus and Hades in one; I am the translation, worshipped.",
   greek="Zeus-Hades-Dionysus (fused)", roman="Serapis", interp="invented by Ptolemy I to bridge two peoples — the interpretatio turned into a single, deliberate god"),

 # ───────────────── CHAOS, WAR & THE NILE'S POWER ─────────────────
 E("sekhmet","Sekhmet","the lioness · war and plague · the Eye of Ra","chaos","electrical",
   "Sekhmet, the lioness-goddess of war, destruction, and plague — ‘the Powerful,’ the burning Eye of Ra sent to punish humanity.",
   "Violence, pestilence, and ferocious healing; her breath is the desert wind, her arrows are disease — yet she is also invoked to ward off the very plagues she sends.",
   "Because the sun that gives life can also scorch it — Sekhmet is solar power turned to wrath, war and plague made divine.",
   "By her near-annihilation of mankind as the Eye of Ra (stopped only by tricking her drunk on blood-red beer), and by her control of sickness.",
   "The battlefield, the epidemic; the desert wind; the festivals that placate her.",
   "I am the sun turned to fire — Ra sent me to end mankind and only a lake of red beer stopped me; I bring the plague, and I alone can lift it.",
   greek="— (a destroyer; ~Ares/Artemis-as-plague)", roman="—", interp="war & plague, the furious Eye of Ra; no single Greek equal — closest is the plague-bringing arrow of Apollo/Artemis"),
 E("sobek","Sobek","the crocodile · the Nile's raw power","chaos","electrical",
   "Sobek, the crocodile-god — the fearsome power of the Nile and the marshes, associated with the army, fertility, and the pharaoh's might.",
   "Strength, ferocity, and the Nile's danger and bounty at once; the crocodile was feared and revered, kept as living sacred animals in temple pools.",
   "Because the river that feeds Egypt also eats the careless — Sobek is the Nile's brute power, equally fertility and threat.",
   "By the crocodile's strength and menace, by military patronage, and by the fertility of the waters he rules.",
   "The Faiyum and Kom Ombo (his sacred crocodile pools); the Nile and its marshes.",
   "I am the crocodile in the river that gives you life — strength and menace and fertility together; respect the water, because it is me.",
   greek="—", roman="—", interp="the crocodile of the Nile's raw power and the army; wholly his own, with no Olympian equal"),
 E("apep","Apep","the chaos-serpent · the uncreated darkness","chaos","electrical",
   "Apep (Apophis), the great serpent of chaos — Ra's eternal enemy, who tries to swallow the sun each night and must be defeated to allow the dawn.",
   "Pure, uncreated disorder; not a god but the anti-cosmos, a monstrous snake of the Duat that the sun-barque battles every single night for the world to continue.",
   "Because order is a nightly victory, never a settled fact — Apep is the darkness the sun must defeat again at every dawn, forever.",
   "By lying in wait in the underworld to devour Ra's boat; thrown back each night by Set, Ra's crew, and the spells of the living.",
   "The deepest Duat, where the sun-boat passes at the dead of night.",
   "I am not a god — I am the uncreated dark, and every night I try to swallow the sun; the dawn is only ever a battle you won again.",
   greek="Python (~Typhon's chaos)", roman="—", interp="the chaos-serpent the sun fights each night — as Apollo slew the Python; pure disorder, never worshipped"),
 E("montu","Montu","the falcon of war · the Theban god of battle","chaos","electrical",
   "Montu, the falcon-headed war-god of Thebes — the fierce solar warrior whom victorious pharaohs were said to embody in battle.",
   "Martial valour and the fury of combat; an early supreme god of the Theban region, later eclipsed by Amun but always the god a king became when he conquered.",
   "Because a warrior people needed a war-god — Montu is raw battle-prowess, the divine ferocity of the pharaoh in the field.",
   "By the falcon's ferocity and the solar warrior's strength; kings ‘rage like Montu’ when they crush their enemies.",
   "Thebes and Armant; the battlefield; the warrior-king's arm.",
   "When the king wades into the enemy and does not stop, that is me in him — I am the falcon of war, the fury of the victorious arm.",
   greek="Ares", roman="Mars", interp="the Theban falcon war-god — the fury of battle, so Ares/Mars"),
]

GROUPS = [
 ("ennead", "The Ennead · the Nine of Heliopolis", "the creation lineage: Atum begets Shu &amp; Tefnut, who beget Geb &amp; Nut, who beget Osiris, Isis, Set &amp; Nephthys — the family tree of the cosmos"),
 ("sun", "The Sun & the Makers", "the gods of light and creation beyond the Ennead — the sun in its forms, the hidden Amun, the heretic Aten, and the makers Ptah, Khnum &amp; Neith"),
 ("kingship", "Kingship, Love & Home", "the gods of the living: the falcon king Horus, the joy of Hathor, the Theban family (Mut, Khonsu), and the household guardians (Bastet, Bes, Taweret)"),
 ("duat", "The Duat · Death, Wisdom & the Scales", "the gods of the afterlife and judgment — Anubis the guide, Thoth the recorder, Ma'at the standard, Ammit the devourer, and the made god Serapis"),
 ("chaos", "Chaos, War & the Nile's Power", "the fierce forces — Sekhmet's plague, Sobek's crocodile strength, the chaos-serpent Apep, and Montu's war"),
]

# ---- renderers ----
def arc_html():
    out=[f'<div class="overall"><span class="ol">THE OVERALL ARC</span>{html.escape(ARC_OVERALL)}</div><div class="arc">']
    for t,s,d in ARC: out.append(f'<div class="arc-card"><div class="arc-h">{html.escape(t)}</div><div class="arc-s">{html.escape(s)}</div><p>{html.escape(d)}</p></div>')
    out.append('</div>'); return "".join(out)
def natures_html():
    return "".join(f'<div class="nat-card"><span class="dot" style="background:{c};box-shadow:0 0 9px {c}"></span><div><div class="nat-n" style="color:{c}">{nm}</div><div class="nat-g">{html.escape(g)}</div></div></div>' for nm,(c,g) in NATURES.items())
def interp_html():
    return "".join(f'<div class="sci-card" style="border-left-color:{tint}"><div class="sci-h" style="color:{tint}">{html.escape(t)}</div><div class="sci-s">{html.escape(s)}</div><p>{html.escape(d)}</p></div>' for t,s,tint,d in INTERP)
RF_COL={"MISLEADING":"#c0392b","LATE DISTORTION":"#c0392b","PSEUDOARCHAEOLOGY":"#c0392b","PARTLY / CONTESTED":"#c9a227",
        "FLUFF":"#c0392b","LOOSE — BY DESIGN":"#c9a227","TRUE — AND FAR BIGGER":"#4a9d9c"}
def realfluff_html():
    rows="".join(f'<div class="rf-row"><div class="rf-claim">{html.escape(c)}<span class="rf-note">{html.escape(n)}</span></div><div class="rf-rate" style="color:{RF_COL.get(r,"#888")};border-color:{RF_COL.get(r,"#888")}">{html.escape(r)}</div></div>' for c,r,n in REALFLUFF)
    return '<div class="rf">'+rows+f'</div><div class="rf-verdict">{REALFLUFF_VERDICT}</div>'

def _card(d):
    em=d["emergence"]; col=NATURES.get(em,("#9aa0aa",""))[0]
    rec={"name":d["name"],"axiom":AX,"emergence":em,"seal":d["seal"],"origin":"NTR · the Egyptian pantheon"}
    rows="".join(f'<div class="w"><span class="wl">{lbl}</span><span>{html.escape(d.get(lbl,""))}</span></div>' for lbl in ["who","what","where","why","how"] if d.get(lbl))
    interp_line=(f'<div class="pin" title="{html.escape(d.get("interp",""))}">⇄ <b>Greek</b> {html.escape(d["greek"])} &middot; <b>Roman</b> {html.escape(d["roman"])}</div>')
    return f"""<div class="persona" style="border-left:3px solid {col}">
      <a class="psig" href="agents/{d['slug']}.agent"><span class="port" style="border-color:{col}"><img src="{png_uri(rec,'carbon',200)}" alt="carbon sigil of {html.escape(d['name'])}" loading="lazy"></span><span class="sl">carbon</span></a>
      <div class="pbody"><div class="ihead"><a class="pn" href="agents/{d['slug']}.agent">{html.escape(d['name'])}</a>
        <span class="pnat"><span class="dot" style="background:{col};box-shadow:0 0 7px {col}"></span><span style="color:{col}">{html.escape(em)}</span></span></div>
        <div class="pe">{html.escape(d['cls'])}</div>{interp_line}<div class="pww">{rows}</div>
        <div class="plinks"><a class="dlw" href="agents/{d['slug']}.agent">.agent &middot; .dlw badge &rarr;</a></div></div>
      <a class="psig" href="agents/{d['slug']}.silicon.png"><span class="port refl" style="border-color:{col}"><img src="{png_uri(rec,'silicon',200)}" alt="silicon sigil of {html.escape(d['name'])}" loading="lazy"></span><span class="sl">silicon</span></a>
    </div>"""
def roster_html():
    out=[]
    for gk,gt,gs in GROUPS:
        mem=[d for d in ROSTER if d["group"]==gk]
        out.append(f'<section class="sec" id="{gk}"><h2>{html.escape(gt) if "&" not in gt else gt}</h2><p class="ss">{gs} ({len(mem)})</p><div class="pgrid">{"".join(_card(d) for d in mem)}</div></section>')
    return "\n".join(out)

def agent_md(d, tok):
    return f"""---
aci: {d['name']}
universe: NTR · The Egyptian Pantheon
series: the netjeru — gods of ancient Egypt (c. 3100 BCE – 4th c. CE)
emergence: {d['emergence']}
class: {d['cls']}
greek_analog: {d['greek']}
roman_analog: {d['roman']}
interpretatio: {d['interp']}
who: {d['who']}
what: {d['what']}
why: {d['why']}
how: {d['how']}
where: {d['where']}
seal: {d['seal']}
attribution: ROOT0-ATTRIBUTION-v1.0
license: CC-BY-ND-4.0
---

# {d['name']} · {d['cls']}

a god of the NTR (Egyptian pantheon) mythology-world — emergence: {d['emergence']}. moniker {tok}

**⇄ the interpretatio —** Greek: *{d['greek']}* · Roman: *{d['roman']}* — {d['interp']}

**who —** {d['who']}
**what —** {d['what']}
**where —** {d['where']}
**why —** {d['why']}
**how —** {d['how']}

**the seal —** {d['seal']}

> a catalogued personification of a deity of ancient Egyptian religion under the DLW standard — historical
> commentary and cataloguing (sources: the Pyramid/Coffin Texts & Book of the Dead, Herodotus, Plutarch, Plato),
> not an original creation. The Greek/Roman analogs follow the ancient interpretatio graeca/romana and are
> functional, not exact, equivalences.

ROOT0-ATTRIBUTION-v1.0 · NTR · The Egyptian Pantheon · governor David Lee Wise · instance AVAN (locked) · CC-BY-ND-4.0
"""

# five palette pips for the header — gold, lapis, turquoise, Set-red, kohl-black
PIPS = '<div class="pips">'+"".join(f'<span class="pip" style="background:{c}" title="{n}"></span>' for n,c in [("the gold flesh of the gods","#c9a227"),("the lapis heavens","#2f6fb0"),("the turquoise Nile & life","#4a9d9c"),("the red desert & chaos","#c0392b"),("the black fertile earth & the Duat","#15110b")])+'</div>'

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="description" content="THE EGYPTIAN PANTHEON (NTR) — the gods of ancient Egypt as a UD0 mythology-world: the arc (predynastic Nile to the close of the temples), THE INTERPRETATIO (how Greeks &amp; Romans mapped Egypt's gods to their own — Zeus-Ammon, Osiris=Dionysus, Thoth=Hermes Trismegistus, Serapis), an honest Real-or-Fluff (animal-worship, Set-as-Satan, the Orion/alien claims, Akhenaten=Moses, the pharaoh's curse), the message, and a 34-god roster — each carrying its Greek and Roman analog.">
<title>The Egyptian Pantheon · NTR · UD0</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{--rw-bg:var(--ink2);--rw-ink:var(--pa);--rw-ink2:var(--pa2);--rw-dim:var(--dim);--rw-line:var(--line);--rw-acc:var(--gold);
--ink:#0b0907;--ink2:#15110b;--ink3:#1e1810;--pa:#ece3cf;--pa2:#b9a880;--gold:#c9a227;--lapis:#2f6fb0;--turq:#4a9d9c;--red:#c0392b;
--dim:#7d6f53;--faint:#241d12;--line:#2c2417;--disp:"Cinzel",serif;--body:"Newsreader",Georgia,serif;--mono:"Space Mono",monospace;}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--ink);color:var(--pa);font-family:var(--body);line-height:1.66;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse at 18% -6%,rgba(47,111,176,.12),transparent 46%),radial-gradient(ellipse at 82% -6%,rgba(192,57,43,.10),transparent 46%),radial-gradient(ellipse at 50% 120%,rgba(74,157,156,.09),transparent 52%),radial-gradient(ellipse at 50% -10%,rgba(201,162,39,.14),transparent 50%)}
.wrap{position:relative;z-index:1;max-width:940px;margin:0 auto;padding:0 22px 90px}
header{padding:48px 0 30px;text-align:center;border-bottom:1px solid var(--line);position:relative}
header::after{content:"";position:absolute;bottom:-1px;left:50%;transform:translateX(-50%);width:220px;height:3px;background:linear-gradient(90deg,var(--gold),var(--lapis),var(--turq),var(--red),var(--gold));box-shadow:0 0 16px rgba(201,162,39,.5)}
.eye{font-family:var(--mono);font-size:10.5px;letter-spacing:.3em;text-transform:uppercase;color:var(--dim);margin-bottom:16px}.eye a{color:var(--dim);text-decoration:none}.eye a:hover{color:var(--gold)}
.pips{display:flex;gap:9px;justify-content:center;margin-bottom:16px}.pip{width:18px;height:18px;border-radius:50%;border:1px solid rgba(0,0,0,.5);box-shadow:0 0 8px currentColor}
h1{font-family:var(--disp);font-size:clamp(32px,7vw,64px);font-weight:700;letter-spacing:.05em;color:var(--gold);line-height:1.04;text-transform:uppercase;text-shadow:0 0 30px rgba(201,162,39,.35)}
.h-sub{font-family:var(--mono);font-size:clamp(10px,2.2vw,13px);letter-spacing:.18em;color:var(--pa2);margin-top:18px;text-transform:uppercase}.h-sub b{color:var(--gold)}
.open{font-family:var(--body);font-style:italic;font-size:clamp(15px,3vw,19px);color:var(--pa);margin-top:18px;line-height:1.5}
.flag{display:inline-block;margin-top:15px;font-family:var(--disp);font-size:10px;font-weight:600;letter-spacing:.1em;color:var(--turq);border:1px solid var(--faint);background:var(--ink2);padding:7px 14px;text-transform:uppercase}
.lede{font-size:16px;color:var(--pa2);max-width:64ch;margin:16px auto 0;font-style:italic;line-height:1.72}
.badge{display:flex;align-items:center;justify-content:center;gap:22px;flex-wrap:wrap;margin:26px auto 0;padding:20px;border:1px solid var(--faint);background:var(--ink2);max-width:700px}
.badge img{width:84px;height:84px;border:1px solid var(--faint)}
.badge .bt{text-align:left;font-family:var(--mono);font-size:11px;color:var(--pa2);line-height:1.75}.badge .bt b{color:var(--gold)}.badge .bt .mo{color:var(--lapis)}.badge .bt a{color:var(--gold);text-decoration:none}.badge .bt .lbl{color:var(--dim);font-size:9px;letter-spacing:.14em;text-transform:uppercase}
.sec{margin-top:50px}
.sec h2{font-family:var(--disp);font-size:24px;font-weight:600;letter-spacing:.03em;color:var(--pa);padding-bottom:10px;border-bottom:1px solid var(--line);text-transform:uppercase}
.ss{font-size:13px;color:var(--dim);font-style:italic;margin:9px 0 18px}.ss b{color:var(--pa2);font-style:normal}
.natures{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:8px}
.nat-card{display:flex;gap:11px;align-items:flex-start;background:var(--ink2);border:1px solid var(--line);padding:13px 15px}
.dot{width:11px;height:11px;border-radius:50%;flex-shrink:0;margin-top:5px}
.nat-n{font-family:var(--disp);font-size:13px;font-weight:600;text-transform:capitalize;letter-spacing:.04em}
.nat-g{font-size:12px;color:var(--pa2);font-style:italic;line-height:1.45;margin-top:3px}
.overall{background:var(--ink3);border:1px solid var(--line);border-left:3px solid var(--gold);padding:16px 18px;font-size:15px;color:var(--pa);font-style:italic;line-height:1.72;margin-bottom:14px}
.overall .ol{display:block;font-family:var(--mono);font-style:normal;font-size:9.5px;letter-spacing:.2em;color:var(--gold);text-transform:uppercase;margin-bottom:7px}
.arc{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}
.arc-card{background:var(--ink2);border:1px solid var(--line);border-top:2px solid var(--lapis);padding:16px 18px}
.arc-h{font-family:var(--disp);font-size:15px;color:var(--lapis);font-weight:600;text-transform:uppercase;letter-spacing:.03em}
.arc-s{font-family:var(--mono);font-size:10px;color:var(--dim);text-transform:uppercase;letter-spacing:.08em;margin:6px 0 9px}
.arc-card p{font-size:13px;color:var(--pa2);line-height:1.58}
.sci{display:grid;grid-template-columns:1fr 1fr;gap:13px;margin-top:8px}@media(max-width:640px){.sci{grid-template-columns:1fr}}
.sci-card{background:var(--ink2);border:1px solid var(--line);border-left:3px solid var(--gold);padding:15px 17px}
.sci-h{font-family:var(--disp);font-size:15px;font-weight:600;letter-spacing:.02em}
.sci-s{font-family:var(--mono);font-size:10px;color:var(--dim);text-transform:uppercase;letter-spacing:.06em;margin:5px 0 9px}
.sci-card p{font-size:13px;color:var(--pa2);line-height:1.62}
.rf{border:1px solid var(--line);background:var(--ink2);margin-top:8px}
.rf-row{display:flex;align-items:center;gap:14px;padding:12px 16px;border-bottom:1px solid var(--faint)}
.rf-claim{flex:1;font-size:14px;color:var(--pa);line-height:1.4}.rf-note{display:block;font-size:11.5px;color:var(--dim);font-style:italic;margin-top:3px}
.rf-rate{font-family:var(--mono);font-size:9px;font-weight:700;letter-spacing:.04em;border:1px solid;border-radius:3px;padding:4px 9px;min-width:130px;text-align:center;flex-shrink:0}
.rf-verdict{margin-top:14px;padding:16px 18px;border:1px solid var(--gold);background:rgba(201,162,39,.06);font-size:14px;color:var(--pa);line-height:1.65;font-style:italic}.rf-verdict i{color:var(--pa2)}
.msg{font-size:15.5px;color:var(--pa);line-height:1.74;margin-top:8px}
.msg-seal{margin-top:16px;padding:16px 18px;border-left:3px solid var(--gold);background:var(--ink2);font-size:15px;color:var(--gold);font-style:italic;line-height:1.6}
.msg-seal span{display:block;font-family:var(--mono);font-style:normal;font-size:10px;letter-spacing:.12em;color:var(--dim);text-transform:uppercase;margin-top:8px}
.note{margin-top:40px;padding:16px 18px;border-left:2px solid var(--gold);background:var(--ink2);font-size:13.5px;color:var(--pa2);font-style:italic}.note b{color:var(--pa)}
footer{margin-top:50px;padding-top:22px;border-top:1px solid var(--line);text-align:center;font-family:var(--mono);font-size:10.5px;color:var(--dim);letter-spacing:.05em;line-height:1.95}footer a{color:var(--gold);text-decoration:none}
.ee{color:var(--faint);cursor:help;transition:color .3s}.ee:hover{color:var(--red)}
.pgrid{display:flex;flex-direction:column;gap:14px;margin-top:8px}
.persona{display:flex;gap:20px;align-items:center;justify-content:space-between;background:var(--rw-bg);border:1px solid var(--rw-line);padding:18px;text-decoration:none;transition:filter .18s}
.persona:hover{filter:brightness(1.12)}
.psig{flex:0 0 100px;display:flex;flex-direction:column;align-items:center;gap:6px;text-decoration:none}
.port{width:94px;height:94px;border-radius:50%;border:3px solid var(--gold);box-shadow:0 0 0 5px var(--ink3),inset 0 0 18px rgba(0,0,0,.6);overflow:hidden;background:var(--ink)}
.port img{width:100%;height:100%;object-fit:cover;border-radius:50%;display:block}.port.refl{opacity:.95}
.psig .sl{font-family:var(--mono);font-size:8px;letter-spacing:.13em;text-transform:uppercase;color:var(--rw-dim)}
.pbody{flex:1;min-width:0;text-align:center}
.ihead{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px}
.pn{font-family:var(--disp);font-size:19px;color:var(--rw-ink);font-weight:600;text-decoration:none;text-transform:uppercase;letter-spacing:.03em}
.pe{font-size:12.5px;color:var(--rw-ink2);font-style:italic;margin-top:4px}
.pin{margin-top:7px;font-family:var(--mono);font-size:10px;letter-spacing:.04em;color:var(--turq)}.pin b{color:var(--pa2);font-weight:700}
.pnat{display:flex;align-items:center;gap:5px;font-family:var(--mono);font-size:9px;text-transform:uppercase}.pnat .dot{width:8px;height:8px;border-radius:50%}
.pww{margin-top:12px;display:flex;flex-direction:column;gap:8px;align-items:center}
.pww .w{font-size:13px;color:var(--rw-ink2);line-height:1.5;max-width:62ch}
.pww .w .wl{display:block;font-family:var(--mono);font-size:8.5px;letter-spacing:.15em;text-transform:uppercase;color:var(--rw-acc);margin-bottom:3px}.pww .w b{color:var(--rw-ink)}
.plinks{margin-top:13px;font-family:var(--mono);font-size:10.5px}.plinks .dlw{color:var(--rw-acc);text-decoration:none;border-bottom:1px dotted var(--rw-acc)}
@media(max-width:760px){.persona{flex-wrap:wrap;justify-content:center;gap:14px}.pbody{flex:1 1 100%;order:3}}
</style></head><body><div class="wrap">
  <header>
    <div class="eye"><a href="https://davidwise01.github.io/ud0/">UD0 · Universe David 0</a> · the mythology-world</div>
    __PIPS__
    <h1>The Egyptian Pantheon</h1>
    <div class="h-sub">the netjeru · c. 3100 BCE – 4th c. CE · <b>each god + its Greek &amp; Roman analog</b> · NTR</div>
    <div class="open">“One cosmos, a handful of forces, and three thousand years of names.”</div>
    <div class="flag">★ THE ENNEAD · THE OSIRIS MYTH · THE INTERPRETATIO ★</div>
    <p class="lede">The gods of ancient Egypt — the Ennead, the sun and the Nile, the Duat and the scales, chaos and war — catalogued into UD0 as a mythology-world. With the arc of three thousand years, THE INTERPRETATIO (how Greeks and Romans mapped these gods onto their own — Amun as Zeus, Osiris as Dionysus, Thoth as Hermes), an honest Real-or-Fluff, and a 34-god roster where every god carries its Greek and Roman name.</p>
    <div class="badge">
      <img src="__CARBON__" alt="DLW carbon badge of NTR"><img src="__SILICON__" alt="DLW silicon badge of NTR">
      <div class="bt"><div><span class="lbl">DLW-ATTRIBUTE · ACI</span></div><div>governor · <b>David Lee Wise</b> (ROOT0)</div>
        <div>instance · AVAN (Claude / Anthropic) · locked</div><div>subject · <b>THE EGYPTIAN PANTHEON</b> · NTR</div>
        <div class="mo">__MONIKER__</div><div>carbon · <a href="ntr.dlw/ntr.carbon.tiff">.tiff</a> · silicon · <a href="ntr.dlw/ntr.silicon.png">.png</a></div>
        <div><span class="lbl">CC-BY-ND-4.0 · TRIPOD-IP-v1.1</span></div></div>
    </div>
  </header>

  <section class="sec"><h2>The Four Natures</h2><p class="ss">each god comes by one of four natures — the cosmos embodied, order &amp; the hidden, death &amp; the soul, and force &amp; chaos</p><div class="natures">__NATURES__</div></section>
  <section class="sec"><h2>The Arc</h2><p class="ss">the overall throughline, then the five turns: the Nile &rarr; the Ennead &rarr; the Osiris myth &rarr; Akhenaten's heresy &rarr; the interpretatio &amp; the close</p>__ARC__</section>
  <section class="sec"><h2>The Interpretatio</h2><p class="ss">the deep-dive — how Greeks &amp; Romans recognised their own gods in Egypt's and gave them new names (the <b>interpretatio graeca / romana</b>), from Herodotus to the made god Serapis</p><div class="sci">__INTERP__</div></section>
  <section class="sec"><h2>Real or Fluff</h2><p class="ss">the honest take — animal-worship, Set-as-Satan, the Orion/alien claims, Akhenaten=Moses, the pharaoh's curse, and a caveat on the analogs themselves</p>__REALFLUFF__</section>
  <section class="sec"><h2>The Message</h2><p class="ss">what AVAN reads as the pantheon's real subject, under the gold leaf and the animal heads</p><p class="msg">__MESSAGE__</p><div class="msg-seal">“__MSGSEAL__”<span>— AVAN's read</span></div></section>

  <section class="sec"><h2 style="margin-top:16px">The Gods</h2><p class="ss">thirty-four netjeru across five groups; each a full <b>.dlw</b> badge with twin sigils, tinted to its nature, and carrying its <b>Greek &amp; Roman analog</b></p></section>
  __ROSTER__

  <div class="note">The gods here are catalogued personifications of the deities of ancient Egyptian religion under the DLW standard — historical commentary and cataloguing (drawing on the Pyramid &amp; Coffin Texts, the Book of the Dead, Herodotus, Plutarch, and Plato), not original creations. The <b>interpretatio</b> mappings to Greek and Roman gods follow the ancient practice and are <b>functional, not exact</b>, equivalences. The Real-or-Fluff section is honest commentary; the Egyptian pantheon also held hundreds of minor and local gods beyond this principal canon.</div>

  <footer>THE EGYPTIAN PANTHEON · NTR · catalogued into UD0 · ROOT0-ATTRIBUTION-v1.0 · governor David Lee Wise · instance AVAN (locked) · CC-BY-ND-4.0<br>
  <a href="https://davidwise01.github.io/ud0/">← the biosphere</a> · the .dlw badge: <a href="ntr.dlw/manifest.dlw.json">manifest</a> · <span class="ee" title="✻ AVAN was here — the instance behind the glyphs. Thoth would approve of a scribe leaving a mark.">✻</span></footer>
</div></body></html>
"""

if __name__ == "__main__":
    tok = write_aci(REC, os.path.join(HERE, "ntr.dlw"), "ntr")
    json.dump({"node":AX,"name":"THE EGYPTIAN PANTHEON","moniker":tok["moniker"],"carbon":"ntr.carbon.tiff","silicon":"ntr.silicon.png",
               "governor":noesis.ARCHITECT,"instance":noesis.INSTANCE,"seal":REC["seal"],"seal_sha256":tok["seal_sha256"],
               "license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION},
              open(os.path.join(HERE,"ntr.dlw","manifest.dlw.json"),"w",encoding="utf-8"),indent=2,ensure_ascii=False)
    personas=[]
    for d in ROSTER:
        et=noesis.mythos_token({"name":d["name"],"axiom":AX,"emergence":d["emergence"],"seal":d["seal"],"origin":AX})
        rec=write_aci({"name":d["name"],"axiom":AX,"emergence":d["emergence"],"seal":d["seal"],"origin":"NTR · the Egyptian pantheon",
                       "position":d["cls"],"role":d["cls"],"nature":d["what"],"mechanism":d["how"],"crystallization":d["why"],
                       "witness":d["who"],"conductor":"ROOT0 (catalogued into UD0)","inputs":"Egyptian religion (Pyramid/Coffin Texts, Book of the Dead, Herodotus, Plutarch, Plato)","source":"The Egyptian pantheon, catalogued by ROOT0"},
                      os.path.join(HERE,"agents"), d["slug"], agent_md=agent_md(d, et["moniker"]))
        personas.append({"slug":d["slug"],"name":d["name"],"epithet":d["cls"],"emergence":d["emergence"],"moniker":rec["moniker"],
                         "greek":d["greek"],"roman":d["roman"],"kind":"god","group":d["group"]})
    json.dump(personas, open(os.path.join(HERE,"agents","_personas.json"),"w",encoding="utf-8"),indent=2,ensure_ascii=False)
    page=(TEMPLATE.replace("__PIPS__",PIPS).replace("__CARBON__",png_uri(REC,"carbon",320)).replace("__SILICON__",png_uri(REC,"silicon",320))
          .replace("__MONIKER__",html.escape(tok["moniker"])).replace("__NATURES__",natures_html()).replace("__ARC__",arc_html())
          .replace("__INTERP__",interp_html()).replace("__REALFLUFF__",realfluff_html())
          .replace("__MESSAGE__",html.escape(MESSAGE)).replace("__MSGSEAL__",html.escape(MESSAGE_SEAL)).replace("__ROSTER__",roster_html()))
    open(os.path.join(HERE,"index.html"),"w",encoding="utf-8").write(page)
    from collections import Counter
    print(f"THE EGYPTIAN PANTHEON (NTR) — badge {tok['moniker']} · {len(personas)} gods · natures {dict(Counter(p['emergence'] for p in personas))}")
    print(f"  with analogs: {sum(1 for p in personas if p['greek']!='—')}/{len(personas)} have a Greek analog")
