---
titel: '„Blinder Skateboarder“: Roboter springt Kickflips ohne Kamera'
lead: Forscher des DFKI und der TU Darmstadt haben dem humanoiden Roboter Unitree G1 Skateboard-Tricks wie den Kickflip beigebracht, ganz ohne Kamera, Board-Tracking oder Berührungssensoren. Mitte November zeigte der Roboter sein Können in einer Karlsruher Skatehalle, vor der Kamera einer Lokalzeitung.
datum: 2026-12-02
rubrik: forschung
autor: Filip Kucharko
bild: /bilder/lukas-bato-vbbn4xnbfnm-unsplash.webp
bildAlt: Ein umgedrehtes Skateboard liegt auf dem Boden einer Skateanlage (Symbolbild)
bildQuelle: Lukas Bato / Unsplash
einordnung: 'Hinter dem Skateboard steckt eine grundsätzliche Frage: Wie nimmt ein Roboter seine Umgebung wahr, wenn er nichts sieht? Viele Roboter verlassen sich heute auf Kameras. Beim [Laufroboter ROAM der ETH Zürich](https://greifbar.eu/artikel/eth-roboter-wandert-mit-ki-hilfe-ueber-10-kilometer-durch-die-alpen/) gilt schlechte Sicht durch Nebel, Regen oder Dunkelheit noch als ungelöstes Problem. Ein Roboter, der sich auf sein Gefühl verlassen kann, wäre in solchen Situationen im Vorteil, ebenso bei Aufgaben wie dem Ertasten von Gegenständen bspw. in einer Schublade. „Die Anwendungsmöglichkeiten sind eigentlich endlos“, sagte Jeremy Gob, Pressereferent des DFKI, gegenüber ka-news. Noch handelt es sich aber um Grundlagenforschung: Bis solche Roboter im Alltag oder in Fabriken arbeiten, ist es ein weiter Weg.'
quellen:
  - name: TU Darmstadt, IAS – The Blind Skateboarder (Primärquelle, Abstract und Video)
    url: https://www.ias.informatik.tu-darmstadt.de/index.php/Research/Videos
  - name: ka-news.de
    url: https://www.ka-news.de/karlsruhe/freizeit-und-veranstaltungen/skateboardfahrender-roboter-dfki-12-115628778
  - name: shredder.news
    url: https://shredder.news/robot-kickflip/
  - name: arXiv „Blind Dexterity“ (Vorgängerarbeit, gleiche Gruppe)
    url: https://arxiv.org/pdf/2608.29487
aufmacher: false
entwurf: false
---

Ursprünglich wollte niemand einem Roboter Skateboardfahren beibringen. Der Doktorand Aditya Bhatt, der am Lehrstuhl von Prof. Jan Peters forscht, ging einer anderen Frage nach: Wie kann ein Roboter Gegenstände wahrnehmen, ohne sie zu sehen? Statt einer Kamera nutzt der Roboter nur die Sensoren in seinem eigenen Körper, die die Stellung und Bewegung seiner Gelenke messen.

Das funktioniert so: Berührt ein Fuß des Roboters einen Gegenstand, weicht seine Bewegung minimal von der geplanten ab. Genau diese kleine Abweichung wertet ein neuronales Netz aus und leitet daraus ab, wo sich der Gegenstand befindet und wie er sich bewegt. Der Roboter „fühlt“ also mit den Füßen, obwohl er keine Berührungssensoren hat. Er kann sogar gezielt nach Gegenständen tasten, um ihre Position herauszufinden.

Angefangen hat das Team mit einfacheren Aufgaben. Der Roboter sollte einen Fußball finden und mit dem Fuß stoppen, ohne ihn zu sehen, und einen Koffergriff ertasten. Danach wollte das Team wissen, ob der Roboter Gegenstände nicht nur finden, sondern auch mit ihnen umgehen kann. Die Wahl fiel auf das Skateboard. „Das Skateboard war der schwierigste Test, den wir uns vorstellen konnten“, sagte Bhatt gegenüber ka-news. Denn der Roboter muss nicht nur sein eigenes Gleichgewicht halten, sondern gleichzeitig auf ein Brett reagieren, das unter seinen Füßen wegrollt.

Inzwischen beherrscht der Roboter acht Fähigkeiten, darunter Ollie, Shove-it und Kickflip. Beim Kickflip dreht sich das Brett in der Luft einmal um seine Längsachse, bevor der Fahrer wieder darauf landet. Gelernt hat der Roboter das zuerst in einer Simulation, mit sogenanntem Reinforcement Learning: Für gelungene Bewegungen gibt es Belohnungen, für misslungene Abzüge. Über viele Versuche hinweg findet er so heraus, welche Bewegungen zum Ziel führen. Nach eigenen Angaben ist es der erste humanoide Roboter, der Skateboard-Tricks ohne Kamera zeigt. Als Nächstes will Bhatt dem Roboter Railslides beibringen, bei denen das Brett über eine Kante gleitet.
