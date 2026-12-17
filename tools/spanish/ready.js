/* Get-ready units for the Spanish workshops (docs/COURSE-RULES.md, rule 4): the words a workshop uses that no earlier lesson teaches, in
   situations of their own, so the workshop's reading and listening stay new. tools/spanish/build_ready.py puts them into lang/es.js.
   item: [Spanish, English, note, other right answers]. Reviewed 17 December 2026 by an independent reviewer, not by a native reader. */
module.exports=[
{id:"u903",ws:"A1-travel",after:"u41",title:"Camino a la terminal",en:"Finding the bus",
 tip:"Listen for two things when someone helps you: which way to go, and what time it comes. And if you cannot answer, <b>No sé dónde está</b> is a whole reply.",
 speak:"Ask where the toilet is, then where the stop is. Keep both questions short and clear.",
 lessons:[
 {t:"The bus, and what you do not know",tip:"<b>El camión</b> is the everyday Mexican word for a bus, in town or between towns. <b>El autobús</b> is a little more formal: you see it on signs and tickets. <b>La terminal</b> is where long-distance buses leave from. <b>A las diez</b> is \"at ten\".",items:[
  ["el autobús", "the bus", "A little more formal than el camión. You see it on signs and tickets."],
  ["la terminal", "the bus station", "", ["la central de autobuses", "la central camionera", "la terminal de autobuses", "la estación de autobuses", "la estación de camiones", "la terminal de camiones", "la central de camiones"]],
  ["¿Dónde está el baño?", "Where is the toilet?", "", ["¿Dónde está el sanitario?", "¿Dónde están los baños?"]],
  ["No sé dónde está", "I do not know where it is"],
  ["Llega a las diez", "It arrives at ten", "", ["Llega a las 10"]]]},
 {t:"What people ask you",tip:"Someone serving you says <b>quiere</b>, the polite \"you want\". <b>Adónde</b> is \"where to\": use it with going. <b>Dónde</b> asks where something is.",items:[
  ["Dé vuelta a la derecha", "Turn right", "Polite. Gire a la derecha means the same.", ["Gire a la derecha", "Dobla a la derecha", "Doble a la derecha", "Da vuelta a la derecha", "Gira a la derecha"]],
  ["y después a la izquierda", "and then to the left", "Use después or luego for the next step, not entonces.", ["y luego a la izquierda"]],
  ["¿Adónde quiere ir?", "Where do you want to go?", "Polite, to a stranger.", ["¿A dónde quiere ir?", "¿Adónde quieres ir?", "¿A dónde quieres ir?"]],
  ["¿Cuántos boletos quiere?", "How many tickets do you want?", "Polite, to a stranger.", ["¿Cuántos boletos quieres?"]],
  ["¿Sabe dónde está la parada?", "Do you know where the stop is?", "Polite, to a stranger.", ["¿Sabes dónde está la parada?"]]]}]},
{id:"u904",ws:"A1-home",after:"u31",title:"Una visita en casa",en:"A guest at home",
 tip:"A guest hears the same few phrases at every door in Mexico. Learn those whole. The words for rooms and places come first.",
 speak:"Welcome someone at your door, offer a seat, and say where things are.",
 lessons:[
 {t:"Where things are",tip:"<b>Junto a</b> means the same as <b>al lado de</b>: next to. <b>Piso</b> is a floor of a building, and also the floor you walk on.",items:[
  ["La cocina es luminosa", "The kitchen is bright"],
  ["junto a la puerta", "next to the door", "", ["al lado de la puerta"]],
  ["El libro está sobre la mesa", "The book is on the table", "", ["El libro está en la mesa", "El libro está encima de la mesa", "El libro está arriba de la mesa"]],
  ["el segundo piso", "the second floor"],
  ["Este cuarto es pequeño", "This room is small", "", ["Esta habitación es pequeña", "Este cuarto es chico"]]]},
 {t:"Make yourself at home",tip:"<b>Estás en tu casa</b> literally says \"you are in your house\". It is how a Mexican host makes you feel welcome.",items:[
  ["Pasa, por favor", "Come in, please", "To a friend. Pase, to a stranger.", ["Pase, por favor", "Adelante, por favor", "Entra, por favor", "Pásale, por favor", "Pásele, por favor", "Entre, por favor"]],
  ["Estás en tu casa", "Make yourself at home", "To a friend. Está en su casa, to a stranger.", ["Está en su casa", "Siéntete como en tu casa", "Siéntase como en su casa"]],
  ["Siéntate aquí", "Sit here", "To a friend. Siéntese, to a stranger.", ["Siéntese aquí"]],
  ["Puedes dejar tu bolsa aquí", "You can leave your bag here", "", ["Puede dejar su bolsa aquí", "Aquí puedes dejar tu bolsa"]],
  ["¿Me puedes dar pan?", "Can you give me some bread?", "", ["¿Puedes darme pan?", "¿Me das pan?", "¿Me puede dar pan?", "¿Me puedes dar un poco de pan?", "¿Me das un poco de pan?"]]]}]},
{id:"u905",ws:"A2",after:"u59",title:"Cambio de planes",en:"A change of plans",
 tip:"Plans change, and one small word does most of the work: <b>si</b> (if), with no accent. With an accent, sí is \"yes\".",
 speak:"Cancel a plan out loud, give a reason, and suggest another time.",
 lessons:[
 {t:"If it rains",tip:"<b>Así que</b> joins a reason to its result: \"so\". After <b>empezó a</b>, the next verb stays in its dictionary form.",items:[
  ["Si llueve, nos quedamos en casa.", "If it rains, we’ll stay at home.", "", ["Si llueve, nos vamos a quedar en casa.", "Si llueve, vamos a quedarnos en casa.", "Si llueve, nos quedaremos en casa.", "Nos quedamos en casa si llueve."]],
  ["De repente empezó a llover.", "Suddenly it started to rain.", "", ["De pronto empezó a llover.", "Empezó a llover de repente."]],
  ["Mi hermana está cansada, así que no viene.", "My sister is tired, so she isn’t coming.", "", ["Mi hermana está cansada, así que no va a venir."]],
  ["Tenemos una cita a las cinco.", "We have an appointment at five.", "", ["Tenemos cita a las cinco."]],
  ["Nuestra casa está cerca de aquí.", "Our house is near here.", "", ["Nuestra casa queda cerca de aquí."]]]},
 {t:"Suggest something else",tip:"<b>Te propongo</b> is a friendly way to offer something else. <b>Avísame</b> means \"let me know\".",items:[
  ["Ahora no puedo hablar.", "I can’t talk right now.", "", ["No puedo hablar ahora.", "Ahorita no puedo hablar.", "No puedo hablar ahorita.", "En este momento no puedo hablar.", "No puedo hablar en este momento."]],
  ["Te propongo otra hora.", "I suggest another time.", "", ["Propongo otra hora.", "Le propongo otra hora.", "Te sugiero otra hora.", "Sugiero otra hora."]],
  ["¿Vamos a la cafetería de la esquina?", "Shall we go to the café on the corner?", "", ["¿Vamos al café de la esquina?"]],
  ["Gracias por su comprensión.", "Thank you for your understanding.", "", ["Gracias por tu comprensión."]],
  ["Avísame si no puedes venir.", "Let me know if you can’t come.", "", ["Avíseme si no puede venir."]]]}]},
{id:"u906",ws:"A2-services",after:"u67",title:"Hacer una cita",en:"Making an appointment",
 tip:"Offices speak to you politely. Listen for <b>traiga</b>, the polite \"bring\", and <b>debe</b>, the polite \"you must\".",
 speak:"Call an office: confirm your appointment and say what you forgot.",
 lessons:[
 {t:"Before you go",tip:"After <b>debe</b>, the next verb stays in its dictionary form: <b>Debe llegar temprano</b>.",items:[
  ["Traiga una identificación, por favor.", "Please bring an ID.", "Polite.", ["Por favor, traiga una identificación.", "Trae una identificación, por favor."]],
  ["Olvidé los documentos en casa.", "I left the documents at home.", "", ["Dejé los documentos en casa.", "Se me olvidaron los documentos en casa."]],
  ["Quiero revisar la cuenta.", "I want to check the bill."],
  ["Debe llegar temprano.", "You must arrive early.", "Polite.", ["Tiene que llegar temprano.", "Debes llegar temprano.", "Tienes que llegar temprano."]],
  ["¿Puedo confirmar mi cita?", "Can I confirm my appointment?"]]},
 {t:"Is there a space?",tip:"<b>Hay lugar</b> means there is room; <b>un espacio</b> is one free slot. <b>Acabo de</b> means \"I have just\".",items:[
  ["Ya no hay lugar para hoy.", "There’s no space left for today.", "", ["Ya no hay espacio para hoy.", "Ya no hay lugares para hoy.", "No queda lugar para hoy."]],
  ["Hay un espacio el lunes.", "There’s a slot on Monday.", "", ["El lunes hay un espacio.", "Hay lugar el lunes.", "El lunes hay lugar.", "Hay un lugar el lunes."]],
  ["Acabo de recibir tu mensaje.", "I’ve just received your message.", "", ["Acabo de recibir su mensaje."]],
  ["No me llegó la confirmación.", "I didn’t get the confirmation.", "", ["No recibí la confirmación."]],
  ["Llegue a tiempo, por favor.", "Please arrive on time.", "Polite. No accent: llegué means \"I arrived\".", ["Por favor, llegue a tiempo.", "Llega a tiempo, por favor."]]]}]},
{id:"u907",ws:"A2-work",after:"u74",title:"Un día en la oficina",en:"A day at the office",
 tip:"<b>La reunión</b> and <b>la junta</b> both mean \"meeting\", and you will often hear la junta in Mexican offices. <b>Me reúno con</b> says who you meet.",
 speak:"Describe your working day in four short sentences.",
 lessons:[
 {t:"Messages and meetings",tip:"The ending -mente is like \"-ly\": <b>normalmente</b> is \"normally\". Keep the accent in <b>reúno</b>.",items:[
  ["Normalmente salgo a las seis.", "I normally leave at six.", "", ["Salgo normalmente a las seis.", "Normalmente me voy a las seis."]],
  ["Tengo tres mensajes nuevos.", "I have three new messages."],
  ["La reunión empieza a las diez.", "The meeting starts at ten.", "", ["La junta empieza a las diez.", "La reunión inicia a las diez.", "La junta inicia a las diez."]],
  ["Los lunes me reúno con mi jefa.", "On Mondays I meet with my boss.", "Jefa is a woman; jefe is a man.", ["Me reúno con mi jefa los lunes.", "Los lunes me reúno con mi jefe.", "Me reúno con mi jefe los lunes.", "Los lunes tengo junta con mi jefa.", "Los lunes tengo junta con mi jefe."]],
  ["No puedo conectarme a internet.", "I can’t connect to the internet.", "", ["No me puedo conectar a internet.", "No puedo conectarme al internet.", "No me puedo conectar al internet."]]]},
 {t:"Share the work",tip:"<b>Repartimos</b> can be \"we share out\" or \"we shared out\". <b>Pendientes</b> are things still to be done.",items:[
  ["El técnico viene mañana.", "The technician is coming tomorrow.", "", ["El técnico va a venir mañana."]],
  ["Los clientes están contentos.", "The customers are happy.", "", ["Los clientes están felices."]],
  ["Hice una lista para el súper.", "I made a list for the supermarket.", "", ["Hice una lista para el supermercado."]],
  ["Repartimos la comida entre todos.", "We shared out the food among everyone."],
  ["Tengo muchas tareas pendientes.", "I have a lot of tasks still to do.", "La tarea on its own is usually homework.", ["Tengo muchas tareas que hacer.", "Tengo muchas tareas por hacer.", "Tengo muchos pendientes."]]]}]},
{id:"u908",ws:"A2-meals",after:"u82",title:"Cena para un grupo",en:"Dinner for a group",
 tip:"In Mexico <b>la cena</b> is the evening meal, and a dish on the menu is <b>un platillo</b>.",
 speak:"Order for a group: say how many you are and what some people need.",
 lessons:[
 {t:"How many of you",tip:"To say how many you are, use <b>somos</b>: <b>Somos seis personas</b>.",items:[
  ["La cena está lista.", "Dinner is ready.", "", ["Ya está la cena.", "Ya está lista la cena."]],
  ["Somos seis personas.", "There are six of us.", "", ["Somos seis."]],
  ["¿Qué platillos me recomienda?", "Which dishes do you recommend?", "Polite.", ["¿Qué platos me recomienda?", "¿Qué platillos recomienda?", "¿Qué platillos me recomiendas?", "¿Qué platillos recomiendas?", "¿Qué platos recomienda?", "¿Qué platos me recomiendas?"]],
  ["Mis papás necesitan ayuda.", "My parents need help.", "", ["Mis padres necesitan ayuda."]],
  ["¿Tiene otras mesas?", "Do you have any other tables?", "Polite.", ["¿Tienen otras mesas?", "¿Tienes otras mesas?"]]]},
 {t:"The order changes",tip:"<b>Un pedido</b> is an order. <b>Alguna</b> goes before a feminine word: <b>alguna preferencia</b>.",items:[
  ["Quiero hacer un pedido.", "I’d like to place an order.", "", ["Quisiera hacer un pedido.", "Me gustaría hacer un pedido."]],
  ["Cambió el plan: ahora es el sábado.", "The plan changed: now it’s on Saturday.", "", ["El plan cambió: ahora es el sábado."]],
  ["Los precios se mantienen.", "The prices are staying the same.", "", ["Los precios se mantienen igual.", "Los precios siguen igual."]],
  ["Vienen dos grupos más.", "Two more groups are coming.", "", ["Vienen otros dos grupos.", "Van a venir dos grupos más."]],
  ["¿Tiene alguna preferencia?", "Do you have any preference?", "Polite.", ["¿Tienes alguna preferencia?", "¿Tienen alguna preferencia?"]]]}]},
{id:"u909",ws:"B1",after:"u101",title:"Cuando algo sale mal",en:"When something goes wrong",
 tip:"Words for telling how a problem came up and how you got out of it. The small joining words matter most: however, although, even so.",
 speak:"Tell someone about a trip that went wrong, in five sentences.",
 lessons:[
 {t:"The problem comes up",tip:"Problems \"come up\" with <b>surgió</b>. <b>Sin embargo</b> means \"however\".",items:[
  ["El vuelo llegó a la hora prevista.", "The flight arrived at the scheduled time.", "", ["El vuelo llegó a la hora programada."]],
  ["Compramos los regalos con anticipación.", "We bought the presents in advance.", "", ["Compramos los regalos con tiempo."]],
  ["Me gusta; sin embargo, es muy caro.", "I like it; however, it’s very expensive.", "", ["Me gusta; sin embargo, es muy cara."]],
  ["Surgió un gasto que no esperábamos.", "An expense came up that we weren’t expecting."],
  ["Cuando salía de la casa, sonó el teléfono.", "As I was leaving the house, the phone rang.", "", ["Cuando salía de casa, sonó el teléfono.", "Cuando estaba saliendo de la casa, sonó el teléfono.", "Cuando iba saliendo de la casa, sonó el teléfono."]]]},
 {t:"Finding a way out",tip:"<b>Aunque</b> joins two facts that pull against each other: \"even though\".",items:[
  ["Se lo dije varias veces.", "I told him several times.", "", ["Le dije varias veces."]],
  ["Al final decidí quedarme.", "In the end I decided to stay."],
  ["Esta ruta es más larga, pero más segura.", "This route is longer but safer."],
  ["Juntos buscamos una solución.", "We looked for a solution together.", "", ["Buscamos una solución juntos.", "Buscamos juntos una solución."]],
  ["Continuamos aunque estaba lloviendo.", "We carried on even though it was raining.", "", ["Seguimos aunque estaba lloviendo.", "Continuamos aunque llovía.", "Seguimos aunque llovía."]]]},
 {t:"Looking back",tip:"<b>Aun así</b> means \"even so\". <b>Conviene</b> gives advice politely: \"it’s a good idea to\".",items:[
  ["Aun así, vale la pena.", "Even so, it’s worth it."],
  ["Vine a disfrutar, no a trabajar.", "I came to enjoy myself, not to work.", "", ["Vine a divertirme, no a trabajar."]],
  ["Mi abuela me enseñó a cocinar.", "My grandmother taught me to cook."],
  ["En mi opinión, nadie es culpable.", "In my opinion, nobody is to blame.", "", ["En mi opinión, nadie tiene la culpa."]],
  ["Conviene prepararse para la lluvia.", "It’s a good idea to get ready for the rain.", "", ["Es buena idea prepararse para la lluvia.", "Es una buena idea prepararse para la lluvia."]]]},
 {t:"Advice for next time",tip:"<b>El mediodía</b> is noon. <b>¿Qué me recomendaría?</b> asks for advice very politely.",items:[
  ["Lo difícil es mantener la calma.", "The hard part is staying calm.", "", ["La parte difícil es mantener la calma."]],
  ["No hay otra forma de hacerlo.", "There’s no other way to do it.", "", ["No hay otra manera de hacerlo.", "No hay otro modo de hacerlo."]],
  ["Me dijeron que cerraban al mediodía.", "They told me they closed at noon.", "", ["Me dijeron que cerraban a mediodía."]],
  ["El arreglo costó menos de lo que pensaba.", "The repair cost less than I thought.", "", ["La reparación costó menos de lo que pensaba.", "El arreglo costó menos de lo que pensé.", "El arreglo costó menos de lo que creía."]],
  ["¿Qué me recomendaría usted?", "What would you recommend?", "Polite.", ["¿Usted qué me recomendaría?", "¿Qué me recomendarías?", "¿Qué recomendaría?", "¿Qué recomendarías?"]]]},
 {t:"During the trip",tip:"<b>Durante</b> goes straight before the event: <b>durante el viaje</b>, during the trip.",items:[
  ["Hay una salida alternativa.", "There’s an alternative exit.", "", ["Hay una salida alterna."]],
  ["Mi compañero eligió el asiento de la ventana.", "My colleague chose the window seat.", "", ["Mi compañera eligió el asiento de la ventana.", "Mi compañero escogió el asiento de la ventana.", "Mi compañera escogió el asiento de la ventana.", "Mi colega eligió el asiento de la ventana."]],
  ["No usó el celular durante el viaje.", "She didn’t use her phone during the trip.", "", ["No usó su celular durante el viaje.", "No usó su teléfono durante el viaje.", "No usó el teléfono durante el viaje."]]]}]},
{id:"u910",ws:"B1-housing",after:"u113",title:"Arreglos en casa",en:"Repairs at home",
 tip:"What you need when something at home breaks: what is wrong, when they can come, and what you agreed.",
 speak:"Call the plumber. Say what is wrong and agree a time.",
 lessons:[
 {t:"What is wrong",tip:"<b>Gotea</b> is \"it drips\". <b>Entre</b> gives a range: <b>entre las dos y las tres</b>.",items:[
  ["La regadera gotea toda la noche.", "The shower drips all night."],
  ["El plomero no ha llegado.", "The plumber hasn’t arrived.", "", ["No ha llegado el plomero."]],
  ["Llega entre las dos y las tres.", "He arrives between two and three."],
  ["Acordamos pagar la mitad cada uno.", "We agreed to pay half each.", "", ["Quedamos en pagar la mitad cada uno.", "Acordamos pagar cada uno la mitad.", "Acordamos que cada uno pagaría la mitad."]],
  ["Lo pidieron por escrito.", "They asked for it in writing."]]},
 {t:"It takes longer",tip:"<b>Se alargó</b> says that something went on longer than planned. After <b>en cuanto</b>, something still to come takes the subjunctive: <b>llegue</b>.",items:[
  ["Me falta una pieza del rompecabezas.", "I’m missing a piece of the jigsaw."],
  ["El dueño anterior pintó la cocina.", "The previous owner painted the kitchen.", "", ["La dueña anterior pintó la cocina.", "El antiguo dueño pintó la cocina."]],
  ["La fiesta se alargó hasta las tres.", "The party went on until three.", "", ["La fiesta duró hasta las tres.", "La fiesta siguió hasta las tres."]],
  ["Te llamaré en cuanto llegue.", "I’ll call you as soon as I arrive.", "", ["Te llamo en cuanto llegue.", "En cuanto llegue, te llamo.", "En cuanto llegue, te llamaré.", "Te llamaré tan pronto como llegue.", "Te marco en cuanto llegue."]],
  ["No hemos observado ningún cambio.", "We haven’t observed any change.", "", ["No hemos notado ningún cambio.", "No hemos visto ningún cambio."]]]}]},
{id:"u911",ws:"B1-appointments",after:"u124",title:"Formularios y avisos",en:"Forms and notices",
 tip:"The words of every office: what you fill in, what they send you, and what went missing.",
 speak:"Explain a mistake with a booking: what you sent, and what they told you.",
 lessons:[
 {t:"Your name and details",tip:"<b>Sus datos</b> are your details: name, address, phone. <b>En línea</b> is \"online\".",items:[
  ["Escriba su nombre y sus datos aquí.", "Write your name and details here.", "Polite.", ["Escriba aquí su nombre y sus datos.", "Escribe tu nombre y tus datos aquí.", "Escribe aquí tu nombre y tus datos."]],
  ["El formulario de registro está en línea.", "The registration form is online."],
  ["Gracias por su atención.", "Thank you for your attention.", "", ["Gracias por tu atención."]],
  ["Mi hija encontró las llaves.", "My daughter found the keys."],
  ["Tenía las fotos guardadas en la computadora.", "I had the photos saved on the computer."]]},
 {t:"What they told you",tip:"<b>Resultó</b> is \"it turned out\". <b>Ya habían cerrado</b> tells what had happened before you arrived.",items:[
  ["La película resultó muy buena.", "The film turned out to be very good.", "", ["La película resultó ser muy buena."]],
  ["Pusieron un aviso en la puerta.", "They put a notice on the door."],
  ["Cuando llegamos, ya habían cerrado.", "When we arrived, they had already closed.", "", ["Ya habían cerrado cuando llegamos."]],
  ["Me ofreció un café.", "She offered me a coffee."],
  ["Me prometió que iba a venir.", "He promised me he was going to come.", "", ["Me prometió que vendría."]]]},
 {t:"What is still missing",tip:"<b>Faltaba</b> says that something was missing. <b>Indique</b> is how a form asks you for something.",items:[
  ["Solo faltaba el postre.", "Only the dessert was missing."],
  ["Podemos comunicarnos por correo.", "We can get in touch by email.", "", ["Nos podemos comunicar por correo.", "Podemos comunicarnos por correo electrónico.", "Nos podemos comunicar por correo electrónico.", "Podemos ponernos en contacto por correo."]],
  ["Todavía no hay una fecha definitiva.", "There’s no definite date yet.", "", ["Aún no hay una fecha definitiva.", "Todavía no hay fecha definitiva.", "Aún no hay fecha definitiva."]],
  ["Indique su número de teléfono.", "Give your phone number.", "Polite, on a form.", ["Indica tu número de teléfono.", "Dé su número de teléfono.", "Escriba su número de teléfono."]],
  ["¿Qué hará usted en las vacaciones?", "What will you do in the holidays?", "Polite.", ["¿Qué va a hacer usted en las vacaciones?", "¿Qué vas a hacer en las vacaciones?", "¿Qué harás en las vacaciones?", "¿Qué hará en las vacaciones?", "¿Qué va a hacer en las vacaciones?", "¿Qué van a hacer en las vacaciones?"]]]}]},
{id:"u912",ws:"B1-community",after:"u136",title:"Organizar un evento",en:"Organising an event",
 tip:"Planning something with other people: the idea, the announcement, and who does what.",
 speak:"Plan a neighbourhood party: who does what, and when.",
 lessons:[
 {t:"An idea",tip:"<b>Tu propuesta</b> is \"your proposal\". <b>Dividiremos</b> is \"we will split\".",items:[
  ["Vamos a organizar una fiesta sorpresa.", "We’re going to organise a surprise party."],
  ["Tu propuesta me parece muy buena.", "I think your proposal is very good.", "", ["Creo que tu propuesta es muy buena.", "Pienso que tu propuesta es muy buena.", "Creo que su propuesta es muy buena.", "Su propuesta me parece muy buena."]],
  ["Esta chamarra te protegería del frío.", "This jacket would protect you from the cold."],
  ["El evento empieza a las siete.", "The event starts at seven.", "", ["El evento inicia a las siete."]],
  ["Dividiremos los gastos entre todos.", "We’ll split the costs between all of us."]]},
 {t:"Telling people",tip:"<b>El anuncio</b> can be an advert or an announcement. <b>Adecuado</b> is \"suitable\".",items:[
  ["Vi el anuncio en el periódico.", "I saw the advert in the newspaper."],
  ["Buscamos un lugar adecuado para la boda.", "We’re looking for a suitable place for the wedding.", "", ["Estamos buscando un lugar adecuado para la boda."]],
  ["Publicaremos las fotos mañana.", "We’ll publish the photos tomorrow.", "", ["Mañana publicaremos las fotos."]],
  ["Iremos en dos carros.", "We’ll go in two cars.", "", ["Iremos en dos coches.", "Vamos a ir en dos carros."]],
  ["Ayer enviamos las invitaciones.", "Yesterday we sent the invitations.", "", ["Enviamos las invitaciones ayer."]]]},
 {t:"Who does what",tip:"<b>Se encarga de</b> says who is in charge of something.",items:[
  ["¿Quién se encarga de la música?", "Who’s in charge of the music?", "", ["¿Quién está a cargo de la música?"]],
  ["El curso tiene diez sesiones.", "The course has ten sessions."],
  ["Todos los participantes recibieron un premio.", "All the participants got a prize."]]}]},
{id:"u913",ws:"B2-workplace",after:"u165",title:"Opiniones y decisiones",en:"Views and decisions",
 tip:"The language of weighing things up: what someone thinks, what worries them, and what they decide.",
 speak:"Disagree politely with an idea at work, then suggest a trial.",
 lessons:[
 {t:"What they think",tip:"<b>Considera que</b> is a formal way to say what someone thinks. <b>Duda de</b> is \"doubts\".",items:[
  ["La directora considera que el plan es bueno.", "The director thinks the plan is good.", "", ["La directora cree que el plan es bueno.", "El director cree que el plan es bueno.", "El director considera que el plan es bueno.", "La directora piensa que el plan es bueno.", "El director piensa que el plan es bueno."]],
  ["Nadie duda de la importancia del agua.", "Nobody doubts the importance of water."],
  ["El ruido afecta la concentración.", "Noise affects concentration.", "", ["El ruido afecta a la concentración."]],
  ["Hicimos una prueba antes de comprarlo.", "We did a test before buying it.", "", ["Hicimos una prueba antes de comprarla."]],
  ["Hay que evaluar los resultados.", "We have to evaluate the results.", "", ["Tenemos que evaluar los resultados.", "Debemos evaluar los resultados."]]]},
 {t:"Fair or not",tip:"<b>Al parecer</b> is \"apparently\". The word for \"and\" becomes <b>e</b> before an i sound: <b>desigual e injusto</b>.",items:[
  ["Gracias a su apoyo pude terminar.", "Thanks to your support I was able to finish.", "", ["Gracias a tu apoyo pude terminar."]],
  ["No tengo ninguna objeción.", "I have no objection.", "", ["No tengo objeciones.", "No tengo objeción."]],
  ["Pidieron un precio razonable.", "They asked for a reasonable price."],
  ["El reparto fue desigual e injusto.", "The share-out was unequal and unfair.", "", ["La repartición fue desigual e injusta.", "La división fue desigual e injusta."]],
  ["Al parecer, tienen gustos distintos.", "Apparently they have different tastes.", "", ["Al parecer, tienen gustos diferentes.", "Parece que tienen gustos distintos.", "Parece que tienen gustos diferentes."]]]},
 {t:"It depends",tip:"After <b>sugiero que</b> the next verb is in the subjunctive: <b>lleguemos</b>.",items:[
  ["Toda regla tiene excepciones.", "Every rule has exceptions.", "", ["Todas las reglas tienen excepciones."]],
  ["No quiero depender de nadie.", "I don’t want to depend on anybody."],
  ["¿Qué tipo de música te gusta?", "What kind of music do you like?", "", ["¿Qué tipo de música le gusta?", "¿Qué clase de música te gusta?"]],
  ["Las relaciones a distancia son difíciles.", "Long-distance relationships are hard."],
  ["Sugiero que lleguemos temprano.", "I suggest we arrive early.", "", ["Propongo que lleguemos temprano."]]]},
 {t:"Reasons and worries",tip:"<b>Asistieron</b> looks like \"assisted\", but it means \"attended\".",items:[
  ["Busco un trabajo permanente.", "I’m looking for a permanent job.", "", ["Estoy buscando un trabajo permanente.", "Busco un trabajo fijo.", "Busco un trabajo de planta."]],
  ["Su salud es mi mayor preocupación.", "Her health is my biggest worry."],
  ["Renunció por motivos personales.", "He resigned for personal reasons.", "", ["Renunció por razones personales."]],
  ["Se reúnen regularmente en línea.", "They meet online regularly.", "", ["Se reúnen en línea regularmente.", "Se reúnen en línea con regularidad."]],
  ["Asistieron más de cien personas.", "More than a hundred people attended.", "", ["Más de cien personas asistieron."]]]},
 {t:"Deciding",tip:"In Spanish you \"take\" decisions: <b>tomar decisiones</b>. <b>Me cuesta trabajo</b> means \"I find it hard\".",items:[
  ["No me permitieron entrar.", "They didn’t let me in.", "", ["No me dejaron entrar.", "No me dejaron pasar."]],
  ["Me cuesta trabajo tomar decisiones.", "I find it hard to make decisions.", "", ["Tomar decisiones me cuesta trabajo.", "Me cuesta tomar decisiones.", "Me resulta difícil tomar decisiones.", "Se me hace difícil tomar decisiones.", "Se me dificulta tomar decisiones."]],
  ["Hay que ajustar el espejo.", "The mirror needs adjusting."],
  ["Quedó satisfecha con el resultado.", "She was satisfied with the result.", "Quedó: how she was left feeling.", ["Estaba satisfecha con el resultado."]],
  ["Esas excusas ya las conozco.", "I know those excuses already.", "The thing comes first, so las repeats it.", ["Ya conozco esas excusas.", "Ya me sé esas excusas."]]]}]},
{id:"u914",ws:"B2-media",after:"u181",title:"Datos y noticias",en:"Facts and news",
 tip:"Words for talking about what a study or an article really says, and for putting a mistake right.",
 speak:"Say what a survey showed, and one thing it did not prove.",
 lessons:[
 {t:"What the study showed",tip:"<b>El bienestar</b> is wellbeing. After <b>influyen</b> comes <b>en</b>: to have an influence on something.",items:[
  ["La encuesta es voluntaria y anónima.", "The survey is voluntary and anonymous."],
  ["El ejercicio mejora el bienestar.", "Exercise improves wellbeing."],
  ["El estudio mostró una gran diferencia.", "The study showed a big difference."],
  ["Muchos se sienten solos.", "Many people feel lonely.", "", ["Mucha gente se siente sola.", "Muchas personas se sienten solas."]],
  ["Las redes influyen en lo que compramos.", "Social media influences what we buy.", "", ["Las redes sociales influyen en lo que compramos."]]]},
 {t:"Answers and doubts",tip:"<b>Ambas</b> is \"both\", for two feminine things. <b>Está demostrado que</b> is \"it has been proven that\".",items:[
  ["Me gustan ambas opciones.", "I like both options.", "", ["Me gustan las dos opciones."]],
  ["Decidieron no responder.", "They decided not to answer.", "", ["Decidieron no contestar."]],
  ["Es inútil discutir con él.", "It’s useless arguing with him.", "", ["No sirve de nada discutir con él."]],
  ["¿Puedo sugerir otra fecha?", "May I suggest another date?", "", ["¿Puedo proponer otra fecha?"]],
  ["Está demostrado que fumar hace daño.", "It’s been proven that smoking is harmful.", "", ["Se ha demostrado que fumar hace daño.", "Está comprobado que fumar hace daño.", "Está demostrado que fumar es dañino."]]]},
 {t:"Putting it right",tip:"<b>De ahora en adelante</b> is \"from now on\". <b>Una rectificación</b> is a published correction.",items:[
  ["Añadimos un poco de sal.", "We added a little salt.", "", ["Agregamos un poco de sal.", "Le agregamos un poco de sal."]],
  ["Los lectores propusieron otro título.", "The readers suggested another title.", "", ["Los lectores sugirieron otro título."]],
  ["La maestra hizo varias correcciones.", "The teacher made several corrections.", "", ["El maestro hizo varias correcciones.", "La profesora hizo varias correcciones.", "El profesor hizo varias correcciones."]],
  ["El periódico publicó una rectificación.", "The newspaper issued a correction.", "", ["El periódico publicó una corrección."]],
  ["De ahora en adelante, pago yo.", "From now on, I’m paying.", "", ["De ahora en adelante, yo pago.", "A partir de ahora, pago yo.", "A partir de ahora, yo pago."]]]},
 {t:"True or not",tip:"<b>Carece de</b> is a formal way to say that something is missing.",items:[
  ["Esa afirmación es falsa.", "That statement is false.", "", ["Esa declaración es falsa."]],
  ["Hay que comprobar la dirección.", "The address needs checking.", "", ["Hay que revisar la dirección.", "Hay que verificar la dirección.", "Hay que checar la dirección."]],
  ["Pronto tendremos noticias.", "We’ll have news soon.", "", ["Tendremos noticias pronto.", "Pronto vamos a tener noticias.", "Vamos a tener noticias pronto."]],
  ["Existe la posibilidad de que llueva.", "There’s a possibility it will rain.", "", ["Hay una posibilidad de que llueva.", "Hay posibilidad de que llueva."]],
  ["El informe carece de datos.", "The report lacks data.", "", ["Al informe le faltan datos."]]]}]},
{id:"u915",ws:"B2",after:"u198",title:"Servicios digitales",en:"Digital services",
 tip:"Words for arguing about new technology: what it makes easier, what it makes harder, and who it leaves out.",
 speak:"Give one advantage and one risk of doing everything online.",
 lessons:[
 {t:"What it offers",tip:"<b>La hora de apertura</b> is when a place opens.",items:[
  ["Guardé las herramientas en el garaje.", "I put the tools away in the garage.", "", ["Guardé las herramientas en la cochera."]],
  ["Prefiero los libros digitales.", "I prefer digital books."],
  ["Los materiales están incluidos.", "The materials are included."],
  ["La hora de apertura cambió.", "The opening time changed.", "", ["Cambió la hora de apertura.", "El horario de apertura cambió.", "Cambió el horario de apertura."]],
  ["Esta ley beneficia a los inquilinos.", "This law benefits tenants."]]},
 {t:"Easier or harder",tip:"After <b>ojalá</b> comes the subjunctive: <b>puedan</b>. <b>Dificulta</b> is \"makes difficult\".",items:[
  ["Me gustó todo, especialmente el final.", "I liked everything, especially the ending.", "", ["Me gustó todo, sobre todo el final."]],
  ["Nadie te garantiza el trabajo.", "Nobody guarantees you the job."],
  ["Ojalá puedan venir.", "I hope they can come.", "", ["Espero que puedan venir."]],
  ["Pedí orientación antes de firmar.", "I asked for guidance before signing."],
  ["La nieve dificulta el acceso.", "Snow makes access difficult."]]},
 {t:"Old and new",tip:"Remember <b>a</b> before a person: <b>sustituir a un amigo</b>.",items:[
  ["No supe cómo utilizarlo.", "I couldn’t work out how to use it.", "No supe: you tried and couldn’t. No sabía: you didn’t know.", ["No supe cómo usarlo.", "No sabía cómo usarlo.", "No sabía cómo utilizarlo."]],
  ["Es el modelo más nuevo.", "It’s the newest model.", "", ["Es el modelo más reciente."]],
  ["Tengo un horario flexible.", "I have flexible hours.", "", ["Tengo horario flexible."]],
  ["Nada puede sustituir a un amigo.", "Nothing can replace a friend.", "", ["Nada puede reemplazar a un amigo."]],
  ["El curso complementa las clases.", "The course complements the classes."]]},
 {t:"Making the most of it",tip:"<b>Aprovechar</b> is to make the most of something while you can.",items:[
  ["Convendría salir antes.", "It would be a good idea to leave earlier.", "", ["Convendría salir más temprano.", "Sería buena idea salir antes.", "Sería una buena idea salir antes.", "Sería buena idea salir más temprano.", "Sería una buena idea salir más temprano."]],
  ["Los usuarios se quejaron del cambio.", "The users complained about the change."],
  ["Hay que aprovechar el buen tiempo.", "We should make the most of the good weather.", "", ["Deberíamos aprovechar el buen tiempo.", "Hay que aprovechar el buen clima.", "Deberíamos aprovechar el buen clima."]],
  ["La tecnología avanza muy rápido.", "Technology moves very fast."],
  ["La oferta es muy atractiva.", "The offer is very attractive."]]},
 {t:"Getting things done",tip:"<b>Los trámites</b> are the official steps and paperwork that an office asks for.",items:[
  ["Supongo que tienes razón.", "I suppose you’re right.", "", ["Supongo que tiene razón."]],
  ["Por fin resolvieron el problema.", "They finally solved the problem.", "", ["Finalmente resolvieron el problema.", "Por fin solucionaron el problema."]],
  ["Los trámites tardaron un mes.", "The paperwork took a month.", "", ["El papeleo tardó un mes."]],
  ["Recibí una llamada telefónica.", "I got a phone call.", "", ["Recibí una llamada."]],
  ["Hay muchas casas abandonadas.", "There are a lot of abandoned houses."]]}]},
{id:"u916",ws:"B2-mobility",after:"u214",title:"Calles y vecinos",en:"Streets and neighbours",
 tip:"Words for a debate about a street: traffic, shops, and what a change would mean for everyone.",
 speak:"Say why you are for or against closing a street to cars.",
 lessons:[
 {t:"The street",tip:"<b>Tránsito</b> means the same as tráfico. You will also see it in official names, like the traffic police. <b>Peatonal</b> means for people on foot.",items:[
  ["Van a restringir el uso del agua.", "They’re going to restrict water use."],
  ["Hay mucho tránsito a esta hora.", "There’s a lot of traffic at this time.", "", ["Hay mucho tráfico a esta hora.", "A esta hora hay mucho tránsito."]],
  ["El centro es zona peatonal.", "The centre is a pedestrian area.", "", ["El centro es una zona peatonal."]],
  ["Los comerciantes abren temprano.", "The shopkeepers open early."],
  ["Pasamos una tarde muy agradable.", "We had a very pleasant afternoon.", "", ["Tuvimos una tarde muy agradable."]]]},
 {t:"The plan",tip:"<b>Fijar</b> is to set something firmly: <b>fijar la fecha</b>.",items:[
  ["Falta fijar la fecha.", "We still have to set the date.", "", ["Todavía tenemos que fijar la fecha.", "Todavía hay que fijar la fecha.", "Todavía falta fijar la fecha."]],
  ["Los críticos elogiaron la obra.", "The critics praised the play."],
  ["En general, estoy de acuerdo.", "In general, I agree."],
  ["El proyecto va a iniciar en marzo.", "The project is going to start in March.", "", ["El proyecto va a empezar en marzo.", "El proyecto va a comenzar en marzo."]],
  ["La oferta es por tiempo limitado.", "The offer is for a limited time."]]},
 {t:"What works",tip:"<b>Basta</b> says that something is enough. <b>Funcionan</b> is \"they work\", for machines and ideas.",items:[
  ["¿Te ayudo a bajar las maletas?", "Shall I help you get the suitcases down?", "", ["¿Le ayudo a bajar las maletas?", "¿Quieres que te ayude a bajar las maletas?"]],
  ["Las luces no funcionan.", "The lights don’t work.", "", ["No funcionan las luces.", "Las luces no sirven."]],
  ["Con una cucharada basta.", "One spoonful is enough.", "", ["Basta con una cucharada.", "Una cucharada es suficiente.", "Con una cucharada es suficiente.", "Una cucharada basta."]],
  ["Quieren ampliar el aeropuerto.", "They want to expand the airport."],
  ["Viven en una casa aislada.", "They live in an isolated house."]]},
 {t:"A clear answer",tip:"<b>La</b> (her, it) is joined to the end of the verb: <b>comprenderla</b>.",items:[
  ["No fue fácil comprenderla.", "It wasn’t easy to understand her.", "", ["No fue fácil entenderla.", "No era fácil entenderla.", "No era fácil comprenderla."]],
  ["Dame una respuesta clara.", "Give me a clear answer.", "", ["Deme una respuesta clara."]],
  ["Nada justifica la violencia.", "Nothing justifies violence."],
  ["Este mapa es muy útil.", "This map is very useful."]]}]},
{id:"u917",ws:"C1",after:"u249",title:"Fuentes y alcances",en:"Sources and scope",
 tip:"Words for reading a report critically: where it comes from, what it shows, and how far it goes.",
 speak:"Say what a report shows, and what it leaves out.",
 lessons:[
 {t:"What the source says",tip:"<b>Señala</b> is \"points out\". <b>Fuentes</b> are sources, and also fountains.",items:[
  ["Nuestras perspectivas son incompatibles.", "Our perspectives are incompatible.", "", ["Nuestros puntos de vista son incompatibles."]],
  ["El autor no cita sus fuentes.", "The author doesn’t cite his sources."],
  ["El informe señala varios errores.", "The report points out several mistakes."],
  ["Fue una visita breve, pero intensa.", "It was a short but intense visit.", "", ["Fue una visita corta, pero intensa."]],
  ["Eso no demuestra nada.", "That doesn’t prove anything.", "", ["Eso no prueba nada."]]]},
 {t:"How far it goes",tip:"<b>Un alcance</b> is how far something reaches. <b>Dadas las circunstancias</b> is \"given the circumstances\".",items:[
  ["El club es exclusivamente para socios.", "The club is exclusively for members.", "", ["El club es exclusivo para socios."]],
  ["El problema tiene un alcance mundial.", "The problem is worldwide in scope.", "", ["El problema es de alcance mundial."]],
  ["Dadas las circunstancias, hicimos lo correcto.", "Given the circumstances, we did the right thing."],
  ["Hubo que pagar un costo adicional.", "We had to pay an additional cost.", "", ["Tuvimos que pagar un costo adicional."]],
  ["El procedimiento dura media hora.", "The procedure takes half an hour.", "", ["El procedimiento tarda media hora."]]]}]},
{id:"u918",ws:"C1-academic",after:"u266",title:"Conclusiones",en:"Drawing conclusions",
 tip:"Words for judging an argument: what follows from it, what does not, and how to say so plainly.",
 speak:"Say why a conclusion goes too far.",
 lessons:[
 {t:"Does it work?",tip:"<b>La eficacia</b> is how well something works. In Spanish you \"take out\" conclusions: <b>sacaron conclusiones</b>.",items:[
  ["Pidieron asesoría legal.", "They asked for legal advice.", "", ["Solicitaron asesoría legal.", "Pidieron consejo legal.", "Pidieron asesoramiento legal."]],
  ["Paga puntualmente cada mes.", "She pays punctually every month.", "", ["Paga puntualmente todos los meses."]],
  ["Dudan de la eficacia del medicamento.", "They doubt the drug’s effectiveness.", "", ["Dudan de la efectividad del medicamento."]],
  ["Las lenguas evolucionan con el uso.", "Languages evolve with use.", "", ["Los idiomas evolucionan con el uso."]],
  ["Sacaron conclusiones opuestas.", "They drew opposite conclusions.", "", ["Llegaron a conclusiones opuestas."]]]},
 {t:"Saying it plainly",tip:"<b>Los tecnicismos</b> are technical words. Use them only with people who know them.",items:[
  ["Sus comentarios eran irrelevantes.", "His comments were irrelevant.", "", ["Sus comentarios fueron irrelevantes."]],
  ["La explicación no es suficientemente clara.", "The explanation isn’t clear enough.", "", ["La explicación no es lo suficientemente clara."]],
  ["Fuimos a recoger el paquete.", "We went to pick up the parcel.", "", ["Fuimos por el paquete."]],
  ["Se disculpó públicamente.", "He apologised publicly.", "", ["Pidió disculpas públicamente."]],
  ["Evita los tecnicismos en tu texto.", "Avoid technical terms in your text.", "", ["Evita los términos técnicos en tu texto.", "Evite los tecnicismos en su texto."]]]}]}
];
