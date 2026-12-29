# -*- coding: utf-8 -*-
gl('es',
'''
T: Tamaño de letra y tamaño de pantalla en Android: en qué se diferencian y cuál conviene cambiar
D: El tamaño de fuente, el tamaño de pantalla, el texto en negrita y la ampliación hacen que un teléfono Android sea más fácil de leer, pero cada uno hace algo distinto. Esta guía explica qué cambia cada ajuste, cuándo usarlo y cómo superar el límite integrado.
A: El tamaño de fuente solo cambia el texto. El tamaño de pantalla lo agranda todo: texto, iconos, botones e imágenes. La ampliación acerca una parte de la pantalla por un momento. Si cuesta leer las palabras, sube primero el tamaño de fuente. Si además cuesta tocar los botones, sube también el tamaño de pantalla. Si el tamaño de fuente máximo sigue siendo pequeño, la aplicación gratuita BigFont lo eleva hasta el 1000%.
H: Qué cambia el tamaño de fuente
P: El tamaño de fuente es el ajuste que necesita la mayoría de la gente. Agranda las letras en mensajes, contactos, correo, ajustes y en todas las aplicaciones que respetan la configuración del sistema, mientras que los iconos y las imágenes se quedan igual. Como solo crece el texto, la distribución de las aplicaciones sigue siendo la misma, solo que se lee con más comodidad.
P: Lo encuentras en Ajustes, dentro de Pantalla, normalmente con el nombre Tamaño de fuente o Tamaño y estilo de fuente. El control deslizante se detiene en un máximo fijado por Android: 200% en Android 14 y versiones posteriores, y alrededor del 130% en las anteriores. Algunos fabricantes añaden uno o dos niveles más, pero para muchas personas con baja visión el techo sigue siendo bajo.
H: Qué cambia el tamaño de pantalla
P: El tamaño de pantalla, llamado Zoom de pantalla en los teléfonos Samsung, escala toda la interfaz. El texto se agranda, y también los iconos, los botones, el teclado y las imágenes. Es útil cuando el problema son las zonas táctiles pequeñas, por ejemplo si sueles tocar la tecla equivocada.
P: A cambio, se pierde espacio. Con un tamaño de pantalla grande cabe menos contenido, así que hay que desplazarse más, y algunas aplicaciones pasan a un diseño apretado. La mayoría de los teléfonos solo ofrecen tres o cuatro niveles, por lo que no puede sustituir a una fuente realmente más grande.
H: Qué hacen el texto en negrita y el alto contraste
P: El texto en negrita engrosa cada letra, y el texto de alto contraste añade un contorno o un color más intenso alrededor de las palabras. Ninguno de los dos hace el texto más grande, pero las letras grises y finas se distinguen mucho mejor, sobre todo al aire libre. No ocupan espacio en pantalla, así que vale la pena activarlos junto con una fuente más grande.
H: Qué hace la ampliación
P: La ampliación es un zoom temporal. Tras activarla en Ajustes, dentro de Accesibilidad, tocas un acceso directo o das tres toques en la pantalla y el teléfono acerca la imagen como una lupa; luego te mueves arrastrando con dos dedos. Es ideal para un detalle pequeño de vez en cuando, como el pie de una foto o el nombre de una calle en un mapa.
P: Para leer a diario resulta cansada, porque hay que mover la vista ampliada de un lado a otro para seguir cada línea. Si necesitas la ampliación todos los días, es que tu tamaño de fuente es demasiado pequeño.
H: ¿Qué ajuste deberías cambiar?
L: El texto es demasiado pequeño pero los botones están bien: sube el tamaño de fuente.
L: El texto y los botones son demasiado pequeños: sube el tamaño de fuente y el tamaño de pantalla.
L: Las letras se ven finas o pálidas: activa el texto en negrita y el texto de alto contraste.
L: Solo necesitas ver un detalle pequeño: usa la ampliación.
L: El tamaño de fuente máximo no basta: usa BigFont para superar el límite.
H: Cómo superar el tamaño de fuente máximo
P: BigFont es una aplicación gratuita para Android que fija el tamaño de fuente del sistema en cualquier valor entre el 100% y el 1000%. Funciona en todas las aplicaciones, no necesita root y muestra una vista previa antes de aplicar. También incluye una prueba de visión de 30 segundos que sugiere un tamaño cómodo.
S: Instala BigFont :: Descárgala gratis en Google Play y ábrela.
S: Permite modificar los ajustes del sistema :: Android lo pide una sola vez. Activa el interruptor y vuelve a la aplicación.
S: Elige un tamaño :: Haz la prueba de visión, elige un nivel de la lista o escribe tu propio porcentaje, y mira la vista previa.
S: Toca Aplicar :: El nuevo tamaño aparece al instante en todas las aplicaciones que respetan el tamaño de fuente del sistema.
P: Empieza con un valor moderado, como 150% o 200%, y úsalo un día. Los tamaños muy grandes pueden cortar el texto en algunas aplicaciones, así que sube poco a poco y pon un tamaño menor solo para esas aplicaciones.
H: Preguntas frecuentes
Q: ¿El tamaño de fuente es lo mismo que el tamaño de pantalla? :: No. El tamaño de fuente solo escala el texto. El tamaño de pantalla escala toda la interfaz, incluidos iconos y botones.
Q: ¿Por qué algunas aplicaciones ignoran mi tamaño de fuente? :: Unas pocas aplicaciones, sobre todo juegos y aplicaciones con diseño propio, usan tamaños de texto fijos y no siguen el ajuste del sistema. El tamaño de pantalla o la ampliación siguen funcionando en ellas.
Q: ¿Una fuente más grande hace el teléfono más lento o gasta más batería? :: No. El tamaño de fuente es solo un ajuste de visualización. No afecta la velocidad ni la batería.
Q: ¿Puedo deshacer el cambio? :: Sí. Regresa el control deslizante a su posición original en Ajustes, o toca restablecer en BigFont para volver al 100% al instante.
''',
'''
T: Cómo poner un tamaño de letra distinto en cada aplicación en Android
D: Android solo tiene un tamaño de fuente para todo el teléfono. Esta guía muestra cómo dar a cada aplicación su propio tamaño, por ejemplo texto grande en la mensajería y texto normal en los mapas, con la aplicación gratuita BigFont.
A: Android por sí solo no puede fijar el tamaño de fuente por aplicación: el ajuste del sistema se aplica a todo el teléfono. Para usar tamaños distintos, instala la aplicación gratuita BigFont, activa la función de tamaño por aplicación y elige un porcentaje para cada aplicación que quieras. Después BigFont cambia el tamaño automáticamente cada vez que abres una de ellas.
H: Por qué un solo tamaño no sirve para todas las aplicaciones
P: Las aplicaciones se diseñan de formas muy distintas. Una aplicación de mensajería es casi todo texto, así que una fuente grande hace la lectura cómoda. Una aplicación bancaria, de mapas o de compras concentra muchos números y botones en una sola pantalla, y esa misma fuente grande puede empujar el texto fuera del borde o tapar botones.
P: Por eso quienes necesitan texto grande suelen terminar conformándose con una fuente demasiado pequeña para leer mensajes, porque una mayor descompone una o dos aplicaciones. Un tamaño propio para cada aplicación resuelve ese dilema.
H: Qué ofrece Android por sí solo
P: En Ajustes puedes cambiar el tamaño de fuente y el tamaño de pantalla, pero ambos se aplican en todas partes. Las versiones recientes de Android permiten elegir un idioma por aplicación, pero no hay una opción equivalente para el tamaño del texto. Algunas aplicaciones tienen su propio ajuste, como el tamaño de fuente de WhatsApp o el zoom de texto de Chrome, pero cada uno solo funciona dentro de esa aplicación y hay que configurarlos uno a uno.
H: Cómo fijar un tamaño por aplicación con BigFont
S: Instala BigFont :: Descárgala gratis en Google Play. Funciona en Android 7.0 y versiones posteriores y no necesita root.
S: Elige tu tamaño general :: Escoge el tamaño de fuente que quieres para todo el teléfono y toca Aplicar. Permite que la aplicación modifique los ajustes del sistema cuando Android lo pida.
S: Activa el tamaño por aplicación :: Abre la función por aplicación y habilita el servicio de accesibilidad de BigFont cuando se te pida. La aplicación solo lo usa para saber qué aplicación está abierta.
S: Elige una aplicación y un tamaño :: Selecciona una aplicación de la lista y ponle su propio porcentaje. Repítelo con cada aplicación que necesite un tamaño distinto.
S: Usa el teléfono con normalidad :: Al abrir una de esas aplicaciones, el texto cambia a su tamaño. Al salir, vuelve tu tamaño general.
H: Tamaños que funcionan bien en la práctica
P: No hay un número perfecto, porque la vista y las pantallas varían, pero estos puntos de partida ayudan. Ajústalos después de un día de uso.
L: Aplicaciones de chat y mensajería: un tamaño grande, por ejemplo del 160% al 200%, porque casi todo es texto.
L: Aplicaciones de correo y de lectura: un tamaño medio o grande, por ejemplo del 140% al 160%.
L: Navegadores: un tamaño medio, por ejemplo del 120% al 140%, porque las páginas web también tienen su propio zoom.
L: Aplicaciones bancarias, de mapas y de compras: un tamaño menor, por ejemplo del 100% al 120%, para que las tablas y los botones sigan cabiendo.
H: Por qué BigFont necesita el servicio de accesibilidad
P: Para cambiar el tamaño en el momento justo, BigFont tiene que saber qué aplicación está en primer plano. En Android, la forma fiable de saberlo es un servicio de accesibilidad. BigFont lo usa únicamente para esta función opcional. No recopila ni comparte lo que ves o escribes, y puedes desactivar el servicio cuando quieras en Ajustes, dentro de Accesibilidad. Todas las demás funciones de la aplicación funcionan sin él.
H: Consejos y solución de problemas
L: Si el tamaño no cambia al abrir una aplicación, comprueba que el servicio de accesibilidad siga activado. Algunos teléfonos lo apagan tras una actualización o un reinicio.
L: En teléfonos con ahorro de batería agresivo, permite que BigFont funcione en segundo plano para que el cambio sea inmediato.
L: Si una pantalla de una aplicación se ve desacomodada, baja el tamaño solo para esa aplicación y deja las demás como están.
L: Para volver a un único tamaño, desactiva la función por aplicación. Tu tamaño general se mantiene.
H: Preguntas frecuentes
Q: ¿Puede Android fijar el tamaño de fuente por aplicación sin una aplicación adicional? :: No. El tamaño de fuente del sistema se aplica a todas las aplicaciones. Solo algunas tienen un ajuste de texto propio.
Q: ¿La función de tamaño por aplicación es gratuita? :: Sí. Forma parte de BigFont, que se descarga gratis.
Q: ¿Funciona en Samsung, Xiaomi, OPPO y otras marcas? :: Sí. Funciona en teléfonos y tabletas Android de las principales marcas, incluidos los plegables, con Android 7.0 o posterior.
Q: ¿Es seguro activar el servicio de accesibilidad? :: BigFont lo usa solo para detectar la aplicación abierta para esta función y no recopila ni comparte el contenido de la pantalla. Puedes desactivarlo cuando quieras.
''',
'''
T: ¿La letra del celular es muy pequeña? 9 formas de leer mejor en Android
D: ¿La letra del celular se ve muy pequeña? Una guía completa para que Android canse menos la vista: letra más grande y en negrita, botones más grandes, mejor contraste, tema oscuro, zoom, lectura en voz alta y una lupa para la letra pequeña impresa.
A: Para que un teléfono Android se lea mejor, sube primero el tamaño de fuente, luego activa el texto en negrita y el alto contraste, aumenta el tamaño de pantalla si cuesta tocar los botones y usa el tema oscuro con un brillo cómodo para reducir el deslumbramiento. Si el tamaño de fuente máximo integrado sigue siendo pequeño, la aplicación gratuita BigFont lo eleva hasta el 1000% y añade una lupa con cámara que lee en voz alta el texto impreso.
H: 1. Sube el tamaño de fuente
P: Es el cambio que más ayuda. Abre Ajustes, entra en Pantalla y mueve el control de Tamaño de fuente hacia la derecha. El texto de los mensajes, los contactos, el correo y la mayoría de las aplicaciones crece al instante. Android se detiene en el 200% en la versión 14 y posteriores, y en torno al 130% en las anteriores.
H: 2. Supera el máximo integrado
P: Si el último nivel del control no basta, instala BigFont desde Google Play. Fija el tamaño de fuente en cualquier valor del 100% al 1000% en todas las aplicaciones, sin root, y su prueba de visión de 30 segundos sugiere un tamaño adecuado para tus ojos. A muchas personas mayores y con baja visión el máximo integrado les resulta pequeño, y esta es la forma más sencilla de superarlo.
H: 3. Activa el texto en negrita y el alto contraste
P: En el mismo menú de Pantalla o de Accesibilidad, activa Texto en negrita y Texto de alto contraste. Las letras se vuelven más gruesas y oscuras, lo que ayuda mucho con el texto gris y fino sobre fondo blanco. Estas opciones no ocupan espacio adicional en pantalla.
H: 4. Aumenta el tamaño de pantalla
P: El tamaño de pantalla, o Zoom de pantalla en Samsung, agranda los iconos, los botones y el teclado junto con el texto. Úsalo si a menudo no atinas a la tecla o al botón que querías tocar. Súbelo de nivel en nivel, porque en cada pantalla cabrá menos contenido.
H: 5. Reduce el deslumbramiento con el tema oscuro y el brillo
P: Una pantalla blanca y brillante cansa la vista, sobre todo por la noche. El tema oscuro muestra texto claro sobre fondo oscuro, y muchas personas con ojos sensibles lo encuentran más suave. Mantén el brillo adaptable activado para que la pantalla se ajuste a la luz de la habitación, y prueba el modo de luz nocturna o de confort visual cuando oscurezca.
H: 6. Da a cada aplicación su propio tamaño
P: Un tamaño perfecto en la aplicación de mensajes puede ser excesivo para los mapas o el banco. Con la función de tamaño por aplicación de BigFont puedes leer los mensajes al 180% y mantener el resto al 120%. La aplicación cambia sola al abrir cada una.
H: 7. Acerca la imagen cuando necesites ver de cerca
P: Activa Ampliación en Ajustes, dentro de Accesibilidad. Un acceso directo o tres toques acercan cualquier parte de la pantalla, lo que resulta práctico para fotos, mapas o aplicaciones que ignoran el tamaño de fuente. En el navegador también puedes pellizcar para ampliar o subir el zoom de texto en sus ajustes.
H: 8. Deja que el teléfono te lea
P: Cuando los ojos están cansados, escuchar es más fácil que leer. Seleccionar para pronunciar (en algunos teléfonos se llama Enunciar selección), en Accesibilidad, lee en voz alta lo que toques en la pantalla. TalkBack va más lejos y lo describe todo, lo que ayuda a quienes apenas ven la pantalla.
H: 9. Usa la cámara como lupa para el papel
P: La letra pequeña no está solo en el teléfono. La lupa de BigFont usa la cámara para ampliar hasta 8 veces etiquetas de medicamentos, recibos y menús de restaurante, con linterna, botón de congelar imagen y alto contraste, y puede leer en voz alta el texto impreso.
H: Configuración rápida en dos minutos
S: Sube el tamaño de fuente :: En Ajustes, dentro de Pantalla, sube el control de tamaño de fuente, o usa BigFont si necesitas más que el máximo.
S: Activa el texto en negrita :: En el mismo menú, activa el texto en negrita y el texto de alto contraste.
S: Elige el tema oscuro :: Activa el tema oscuro y el brillo adaptable.
S: Añade un acceso directo :: Coloca el widget o el mosaico de Ajustes rápidos de BigFont a mano, para cambiar de tamaño con un toque.
H: Preguntas frecuentes
Q: ¿Cuál es la forma más rápida de agrandar el texto en Android? :: Abre Ajustes, entra en Pantalla y sube el tamaño de fuente. Para superar el máximo, instala BigFont y elige un tamaño de hasta el 1000%.
Q: ¿Qué tamaño de fuente es mejor para las personas mayores? :: Depende de la vista y del tamaño de la pantalla. Empieza con la prueba de visión de BigFont y sube un nivel si leer todavía exige esfuerzo.
Q: ¿El tema oscuro es realmente mejor para la vista? :: Reduce el deslumbramiento en habitaciones con poca luz, y a muchas personas les resulta más cómodo. Con luz de día, el texto oscuro sobre fondo claro puede leerse mejor, así que usa el que te resulte más cómodo.
Q: ¿Estos ajustes funcionan en todos los teléfonos Android? :: Sí, aunque los nombres de los menús cambian un poco según la marca. Buscar tamaño de fuente en la aplicación Ajustes te lleva al lugar correcto.
''')
