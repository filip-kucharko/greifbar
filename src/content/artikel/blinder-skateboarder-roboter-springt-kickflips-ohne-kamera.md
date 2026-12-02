---
titel: '„Blinder Skateboarder“: Roboter springt Kickflips ohne Kamera'
lead: Forscher des DFKI und der TU Darmstadt haben es geschafft, dem humanoiden Robotermodell Unitree G1 Skateboard-Tricks, wie einen Kickflip, beizubringen und dabei vollständig auf Kamerasensoren, Board-Tracking oder Berührungssensoren zu verzichten. In einer Karlsruher Skatehalle führte der Roboter seine Tricks Mitte November vor, vor der Kamera einer Lokalzeitung.
datum: 2026-12-02
rubrik: forschung
autor: Filip Kucharko
bild: ''
bildAlt: ''
bildQuelle: ''
einordnung: |-
  Hinter den vielen Experimenten steht eine fundamentale Frage: Wie schaffen es Roboter ihre Umgebung wahrzunehmen, wenn ihnen dabei der Sehsinn fehlt? Die Antwort könnte auf sehr praktische Anwendungen relevant sein. Viele aktuelle Roboter wie auch das System [ROAM der ETH](https://greifbar.eu/artikel/eth-roboter-wandert-mit-ki-hilfe-ueber-10-kilometer-durch-die-alpen/) nennen genau diesen Punkt als Limitation. Was geschieht bei schlechter Sicht?
  Denkbar wären aber auch Anwendungen relevant, bei denen der Roboter bspw. Gegenstände in Schubladen ertasten oder interagieren muss die die Kameras nicht erfassen können. Jeremy Gob, Pressereferent des DFKI, erklärt: "Die Anwendungsmöglichkeiten sind eigentlich endlos."
quellen: []
aufmacher: false
entwurf: true
---

Das Forschungsteam, angeleitet durch Aditya Bhatt, ging ursprünglich, im Rahmen des Projekts "Der blinde Skateboarder", der Frage nach wie Roboter Gegenstände rein durch Interaktion wahrnehmen können. Anstelle von Kameras nutzt der Roboter Sensoren, die die Winkel seiner Gelenke und Bewegungen misst. 

Das System funktioniert folgendermaßen: Berührt ein Fuß des Roboters einen Gegenstand, weicht die tatsächliche Bewegung minimal von der geplanten Bewegung ab. Diese kleine Änderung wertet das System aus. Ein neuronales Netz hat damit gelernt, Informationen über die Position und Bewegung des Gegenstandes abzuleiten. Der Roboter kann somit mit seinen Füßen um sich herum "fühlen" ohne dabei auf echte Berührungssensoren zurückgreifen zu müssen. Er kann gezielt mit seinen Füßen nach Gegenständen tasten, um ihre aktuelle Position herauszufinden.

Begonnen hat das Projekt mit der Aufgabe einen rollenden Fußball zu finden um ihn anschließend mit seinem Fuß zu stoppen, ohne ihn dabei zu sehen. Das Team wollte jedoch herausfinden in wie fern der Roboter in der Lage wäre nicht nur Gegenstände zu lokalisieren sondern auch aktiv zu Interagieren. Warum das Team genau das Skateboard gewählt hat berichtet Bhat folgendermaßen: "Das Skateboard war der schwierigste Test, den wir uns vorstellen konnten." Den der Roboter muss nicht nur seine eigene Balance beachten sondern muss auch die Bewegung des Brettes berücksichtigen.

Der Roboter hat gelernt Tricks wie Ollies, Pop Shove-its und den Kickflip zu machen. Bei einem Kickflip dreht sich das Board in der Luft einmal um seine Längsachse und man landet wieder mit beiden Beinen. Gelernt hat der Roboter dies, indem er für bestimmte Bewegungen Belohnungen oder Bestrafungen in Form von numerischen Rückmeldungen erhält. Das nennt sich Reinforced-Learning und sorgt dafür das der Roboter über mehrere Versuche hinweg herausfindet, welche Bewegungsabläufe zum gewünschten Ergebnis führen.
