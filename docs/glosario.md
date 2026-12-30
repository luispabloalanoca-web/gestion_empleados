# Glosario de Diseño Orientado a Objetos — gestion_empleados_clas3	
							Principios de diseño
Cohesión: Es qué tanto sentido tiene que las variables y métodos vivan juntos en una misma clase o módulo; lo ideal es que todo gire en torno a una sola tarea.

Acoplamiento: Qué tanto depende una clase de cómo están hechas otras por dentro. Mientras menos se entrometan en los detalles internos de las demás, mejor.

Responsabilidad única (SRP): La idea de que una clase debería tener una sola razón para cambiar, evitando mezclar datos, lógica de negocio y presentación en el mismo lugar.

Abierto/cerrado (OCP): Diseñar el código de forma que puedas agregar nuevas funciones creando clases nuevas, sin tener que andar tocando código que ya funciona y está estable.

Sustitución de Liskov (LSP): Si una clase hereda de otra, deberías poder usarla en cualquier parte donde se espere la clase base sin que nada se rompa ni salten errores sorpresa.

Segregación de interfaces (ISP): En lugar de crear interfaces gigantes, es mejor dividirlas en piezas pequeñas para no obligar a las clases a implementar métodos que ni siquiera van a usar.

Inversión de dependencias (DIP): Hacer que la lógica principal dependa de abstracciones y reciba lo que necesita desde afuera, en vez de estar creando sus propias dependencias por dentro.

								Patrones de diseño
Strategy: Meter distintas reglas o algoritmos bajo una misma interfaz para poder intercambiarlos fácilmente y olvidarte de esas largas cadenas de if/elif.

Observer: Una forma de avisarles a varios interesados cuando algo cambia, sin que quien envía el aviso tenga que conocer en detalle a cada destinatario.

Factory Method: Delegar la creación de objetos a métodos o subclases específicas, para que el flujo principal no quede amarrado a clases concretas.

Adapter: Ponerle un "envoltorio" a una clase o servicio externo para traducir su interfaz y hacer que encaje bien con lo que espera nuestro sistema.

Decorator: Agregar comportamientos sobre la marcha envolviendo un objeto con otro que tiene la misma interfaz (muy útil para cosas como logs o auditorías).

Repository: Separar el cómo se guardan y leen los datos de las reglas de negocio, así si mañana cambias de archivo de texto a una base de datos, el resto del código ni se entera.

							Código limpio y nomenclatura
Nombres que revelan la intención: Ponerle nombres claros a variables y funciones para que cualquiera entienda qué hacen al leerlos, sin tener que adivinar.

Funciones pequeñas: Trocear la lógica larga en funciones cortas, con una tarea concreta y pocos parámetros.

Manejo claro de errores: Validar bien lo que entra y lanzar excepciones claras cuando algo falla, en lugar de esconder el error o devolver códigos raros.

Comentarios del porqué: Usar los comentarios para explicar decisiones, restricciones o reglas poco obvias, no para repetir lo que ya es evidente leyendo el código.

								Estilos de escritura:

camelCase: palabras pegadas alternando mayúsculas con la primera en minúscula (calcularSalario). Muy común en JS, Java o C#, aunque no se usa en Python.

PascalCase: cada palabra empieza con mayúscula (CalculadoraSalario). En Python es la norma para las clases.

snake_case: todo en minúsculas separado por guiones bajos (calcular_salario). Es el estándar en Python para variables, funciones y módulos.

UPPER_SNAKE_CASE: todo en mayúsculas con guiones bajos (BONO_GERENTE). Se usa por convención para constantes.

kebab-case: minúsculas separadas por guiones medios (reporte-anual). Muy típico en URLs, rutas web o CSS.

							Programación Orientada a Objetos
POO: Una forma de programar que agrupa datos y comportamiento en "objetos".

Clase: El molde o plantilla que define qué datos (atributos) y acciones (métodos) tendrá un tipo de objeto.

Atributo: Un dato que guarda parte del estado de un objeto o de la clase.

Método: Una función que vive dentro de una clase y trabaja con sus datos.

Constructor (__init__): El método que se encarga de preparar todo e inicializar los datos justo cuando creas un objeto nuevo.

Destructor (__del__): Un método para limpiar recursos cuando un objeto se elimina de la memoria; en Python rara vez hace falta usarlo a mano.

Objeto (instancia): El ejemplar concreto que ya existe en memoria, creado a partir de una clase.

Abstracción: Mostrar solo lo que importa de algo y esconder los detalles complicados de cómo funciona por dentro.

Encapsulamiento: Proteger los datos internos de un objeto para controlar cómo se leen o modifican.

Herencia: Crear una clase nueva a partir de otra para reutilizar lo que ya tiene o darle un comportamiento más específico.

Polimorfismo: La capacidad de que distintos objetos respondan a una misma orden o contrato, pero cada uno a su manera.

						Cómo se aplica en gestion_empleados_clas3
Strategy: Viene perfecto en CalculadoraSalario para quitar los if/elif según el cargo ("Gerente", "Desarrollador"), y también en Notificador para poder cambiar de canal de envío sin líos.

Repository: Se aplica en RepositorioEmpleados para mantener el guardado en empleados.txt completamente separado de los cálculos de sueldo.

Responsabilidad única: Sirve para que Empleado, CalculadoraSalario y GeneradorReportes sigan siendo independientes y no se mezclen.

Destructor (aquí no hace falta): No se usa porque Python ya gestiona la memoria por su cuenta y los archivos se manejan de forma segura usando bloques de contexto (with).

							Convenciones en Python
Clases: PascalCase (ej. Empleado, CalculadoraSalario).

Funciones y métodos: snake_case (ej. calcular_salario, notificar_empleado).

Variables y módulos: snake_case (ej. bonificacion, gestion_empleados.py).

Constantes: UPPER_SNAKE_CASE (ej. ARCHIVO_EMPLEADOS).
EOFcat << 'EOF' > docs/glosario.md
# Glosario de Diseño Orientado a Objetos — gestion_empleados_clas3	
							Principios de diseño
Cohesión: Es qué tanto sentido tiene que las variables y métodos vivan juntos en una misma clase o módulo; lo ideal es que todo gire en torno a una sola tarea.

Acoplamiento: Qué tanto depende una clase de cómo están hechas otras por dentro. Mientras menos se entrometan en los detalles internos de las demás, mejor.

Responsabilidad única (SRP): La idea de que una clase debería tener una sola razón para cambiar, evitando mezclar datos, lógica de negocio y presentación en el mismo lugar.

Abierto/cerrado (OCP): Diseñar el código de forma que puedas agregar nuevas funciones creando clases nuevas, sin tener que andar tocando código que ya funciona y está estable.

Sustitución de Liskov (LSP): Si una clase hereda de otra, deberías poder usarla en cualquier parte donde se espere la clase base sin que nada se rompa ni salten errores sorpresa.

Segregación de interfaces (ISP): En lugar de crear interfaces gigantes, es mejor dividirlas en piezas pequeñas para no obligar a las clases a implementar métodos que ni siquiera van a usar.

Inversión de dependencias (DIP): Hacer que la lógica principal dependa de abstracciones y reciba lo que necesita desde afuera, en vez de estar creando sus propias dependencias por dentro.

								Patrones de diseño
Strategy: Meter distintas reglas o algoritmos bajo una misma interfaz para poder intercambiarlos fácilmente y olvidarte de esas largas cadenas de if/elif.

Observer: Una forma de avisarles a varios interesados cuando algo cambia, sin que quien envía el aviso tenga que conocer en detalle a cada destinatario.

Factory Method: Delegar la creación de objetos a métodos o subclases específicas, para que el flujo principal no quede amarrado a clases concretas.

Adapter: Ponerle un "envoltorio" a una clase o servicio externo para traducir su interfaz y hacer que encaje bien con lo que espera nuestro sistema.

Decorator: Agregar comportamientos sobre la marcha envolviendo un objeto con otro que tiene la misma interfaz (muy útil para cosas como logs o auditorías).

Repository: Separar el cómo se guardan y leen los datos de las reglas de negocio, así si mañana cambias de archivo de texto a una base de datos, el resto del código ni se entera.

							Código limpio y nomenclatura
Nombres que revelan la intención: Ponerle nombres claros a variables y funciones para que cualquiera entienda qué hacen al leerlos, sin tener que adivinar.

Funciones pequeñas: Trocear la lógica larga en funciones cortas, con una tarea concreta y pocos parámetros.

Manejo claro de errores: Validar bien lo que entra y lanzar excepciones claras cuando algo falla, en lugar de esconder el error o devolver códigos raros.

Comentarios del porqué: Usar los comentarios para explicar decisiones, restricciones o reglas poco obvias, no para repetir lo que ya es evidente leyendo el código.

								Estilos de escritura:

camelCase: palabras pegadas alternando mayúsculas con la primera en minúscula (calcularSalario). Muy común en JS, Java o C#, aunque no se usa en Python.

PascalCase: cada palabra empieza con mayúscula (CalculadoraSalario). En Python es la norma para las clases.

snake_case: todo en minúsculas separado por guiones bajos (calcular_salario). Es el estándar en Python para variables, funciones y módulos.

UPPER_SNAKE_CASE: todo en mayúsculas con guiones bajos (BONO_GERENTE). Se usa por convención para constantes.

kebab-case: minúsculas separadas por guiones medios (reporte-anual). Muy típico en URLs, rutas web o CSS.

							Programación Orientada a Objetos
POO: Una forma de programar que agrupa datos y comportamiento en "objetos".

Clase: El molde o plantilla que define qué datos (atributos) y acciones (métodos) tendrá un tipo de objeto.

Atributo: Un dato que guarda parte del estado de un objeto o de la clase.

Método: Una función que vive dentro de una clase y trabaja con sus datos.

Constructor (__init__): El método que se encarga de preparar todo e inicializar los datos justo cuando creas un objeto nuevo.

Destructor (__del__): Un método para limpiar recursos cuando un objeto se elimina de la memoria; en Python rara vez hace falta usarlo a mano.

Objeto (instancia): El ejemplar concreto que ya existe en memoria, creado a partir de una clase.

Abstracción: Mostrar solo lo que importa de algo y esconder los detalles complicados de cómo funciona por dentro.

Encapsulamiento: Proteger los datos internos de un objeto para controlar cómo se leen o modifican.

Herencia: Crear una clase nueva a partir de otra para reutilizar lo que ya tiene o darle un comportamiento más específico.

Polimorfismo: La capacidad de que distintos objetos respondan a una misma orden o contrato, pero cada uno a su manera.

						Cómo se aplica en gestion_empleados_clas3
Strategy: Viene perfecto en CalculadoraSalario para quitar los if/elif según el cargo ("Gerente", "Desarrollador"), y también en Notificador para poder cambiar de canal de envío sin líos.

Repository: Se aplica en RepositorioEmpleados para mantener el guardado en empleados.txt completamente separado de los cálculos de sueldo.

Responsabilidad única: Sirve para que Empleado, CalculadoraSalario y GeneradorReportes sigan siendo independientes y no se mezclen.

Destructor (aquí no hace falta): No se usa porque Python ya gestiona la memoria por su cuenta y los archivos se manejan de forma segura usando bloques de contexto (with).

							Convenciones en Python
Clases: PascalCase (ej. Empleado, CalculadoraSalario).

Funciones y métodos: snake_case (ej. calcular_salario, notificar_empleado).

Variables y módulos: snake_case (ej. bonificacion, gestion_empleados.py).

Constantes: UPPER_SNAKE_CASE (ej. ARCHIVO_EMPLEADOS).
EOFcat << 'EOF' > docs/glosario.md
# Glosario de Diseño Orientado a Objetos — gestion_empleados_clas3	
							Principios de diseño
Cohesión: Es qué tanto sentido tiene que las variables y métodos vivan juntos en una misma clase o módulo; lo ideal es que todo gire en torno a una sola tarea.

Acoplamiento: Qué tanto depende una clase de cómo están hechas otras por dentro. Mientras menos se entrometan en los detalles internos de las demás, mejor.

Responsabilidad única (SRP): La idea de que una clase debería tener una sola razón para cambiar, evitando mezclar datos, lógica de negocio y presentación en el mismo lugar.

Abierto/cerrado (OCP): Diseñar el código de forma que puedas agregar nuevas funciones creando clases nuevas, sin tener que andar tocando código que ya funciona y está estable.

Sustitución de Liskov (LSP): Si una clase hereda de otra, deberías poder usarla en cualquier parte donde se espere la clase base sin que nada se rompa ni salten errores sorpresa.

Segregación de interfaces (ISP): En lugar de crear interfaces gigantes, es mejor dividirlas en piezas pequeñas para no obligar a las clases a implementar métodos que ni siquiera van a usar.

Inversión de dependencias (DIP): Hacer que la lógica principal dependa de abstracciones y reciba lo que necesita desde afuera, en vez de estar creando sus propias dependencias por dentro.

								Patrones de diseño
Strategy: Meter distintas reglas o algoritmos bajo una misma interfaz para poder intercambiarlos fácilmente y olvidarte de esas largas cadenas de if/elif.

Observer: Una forma de avisarles a varios interesados cuando algo cambia, sin que quien envía el aviso tenga que conocer en detalle a cada destinatario.

Factory Method: Delegar la creación de objetos a métodos o subclases específicas, para que el flujo principal no quede amarrado a clases concretas.

Adapter: Ponerle un "envoltorio" a una clase o servicio externo para traducir su interfaz y hacer que encaje bien con lo que espera nuestro sistema.

Decorator: Agregar comportamientos sobre la marcha envolviendo un objeto con otro que tiene la misma interfaz (muy útil para cosas como logs o auditorías).

Repository: Separar el cómo se guardan y leen los datos de las reglas de negocio, así si mañana cambias de archivo de texto a una base de datos, el resto del código ni se entera.

							Código limpio y nomenclatura
Nombres que revelan la intención: Ponerle nombres claros a variables y funciones para que cualquiera entienda qué hacen al leerlos, sin tener que adivinar.

Funciones pequeñas: Trocear la lógica larga en funciones cortas, con una tarea concreta y pocos parámetros.

Manejo claro de errores: Validar bien lo que entra y lanzar excepciones claras cuando algo falla, en lugar de esconder el error o devolver códigos raros.

Comentarios del porqué: Usar los comentarios para explicar decisiones, restricciones o reglas poco obvias, no para repetir lo que ya es evidente leyendo el código.

								Estilos de escritura:

camelCase: palabras pegadas alternando mayúsculas con la primera en minúscula (calcularSalario). Muy común en JS, Java o C#, aunque no se usa en Python.

PascalCase: cada palabra empieza con mayúscula (CalculadoraSalario). En Python es la norma para las clases.

snake_case: todo en minúsculas separado por guiones bajos (calcular_salario). Es el estándar en Python para variables, funciones y módulos.

UPPER_SNAKE_CASE: todo en mayúsculas con guiones bajos (BONO_GERENTE). Se usa por convención para constantes.

kebab-case: minúsculas separadas por guiones medios (reporte-anual). Muy típico en URLs, rutas web o CSS.

							Programación Orientada a Objetos
POO: Una forma de programar que agrupa datos y comportamiento en "objetos".

Clase: El molde o plantilla que define qué datos (atributos) y acciones (métodos) tendrá un tipo de objeto.

Atributo: Un dato que guarda parte del estado de un objeto o de la clase.

Método: Una función que vive dentro de una clase y trabaja con sus datos.

Constructor (__init__): El método que se encarga de preparar todo e inicializar los datos justo cuando creas un objeto nuevo.

Destructor (__del__): Un método para limpiar recursos cuando un objeto se elimina de la memoria; en Python rara vez hace falta usarlo a mano.

Objeto (instancia): El ejemplar concreto que ya existe en memoria, creado a partir de una clase.

Abstracción: Mostrar solo lo que importa de algo y esconder los detalles complicados de cómo funciona por dentro.

Encapsulamiento: Proteger los datos internos de un objeto para controlar cómo se leen o modifican.

Herencia: Crear una clase nueva a partir de otra para reutilizar lo que ya tiene o darle un comportamiento más específico.

Polimorfismo: La capacidad de que distintos objetos respondan a una misma orden o contrato, pero cada uno a su manera.

						Cómo se aplica en gestion_empleados_clas3
Strategy: Viene perfecto en CalculadoraSalario para quitar los if/elif según el cargo ("Gerente", "Desarrollador"), y también en Notificador para poder cambiar de canal de envío sin líos.

Repository: Se aplica en RepositorioEmpleados para mantener el guardado en empleados.txt completamente separado de los cálculos de sueldo.

Responsabilidad única: Sirve para que Empleado, CalculadoraSalario y GeneradorReportes sigan siendo independientes y no se mezclen.

Destructor (aquí no hace falta): No se usa porque Python ya gestiona la memoria por su cuenta y los archivos se manejan de forma segura usando bloques de contexto (with).

							Convenciones en Python
Clases: PascalCase (ej. Empleado, CalculadoraSalario).

Funciones y métodos: snake_case (ej. calcular_salario, notificar_empleado).

Variables y módulos: snake_case (ej. bonificacion, gestion_empleados.py).

Constantes: UPPER_SNAKE_CASE (ej. ARCHIVO_EMPLEADOS).
EOFcat << 'EOF' > docs/glosario.md
# Glosario de Diseño Orientado a Objetos — gestion_empleados_clas3	
							Principios de diseño
Cohesión: Es qué tanto sentido tiene que las variables y métodos vivan juntos en una misma clase o módulo; lo ideal es que todo gire en torno a una sola tarea.

Acoplamiento: Qué tanto depende una clase de cómo están hechas otras por dentro. Mientras menos se entrometan en los detalles internos de las demás, mejor.

Responsabilidad única (SRP): La idea de que una clase debería tener una sola razón para cambiar, evitando mezclar datos, lógica de negocio y presentación en el mismo lugar.

Abierto/cerrado (OCP): Diseñar el código de forma que puedas agregar nuevas funciones creando clases nuevas, sin tener que andar tocando código que ya funciona y está estable.

Sustitución de Liskov (LSP): Si una clase hereda de otra, deberías poder usarla en cualquier parte donde se espere la clase base sin que nada se rompa ni salten errores sorpresa.

Segregación de interfaces (ISP): En lugar de crear interfaces gigantes, es mejor dividirlas en piezas pequeñas para no obligar a las clases a implementar métodos que ni siquiera van a usar.

Inversión de dependencias (DIP): Hacer que la lógica principal dependa de abstracciones y reciba lo que necesita desde afuera, en vez de estar creando sus propias dependencias por dentro.

								Patrones de diseño
Strategy: Meter distintas reglas o algoritmos bajo una misma interfaz para poder intercambiarlos fácilmente y olvidarte de esas largas cadenas de if/elif.

Observer: Una forma de avisarles a varios interesados cuando algo cambia, sin que quien envía el aviso tenga que conocer en detalle a cada destinatario.

Factory Method: Delegar la creación de objetos a métodos o subclases específicas, para que el flujo principal no quede amarrado a clases concretas.

Adapter: Ponerle un "envoltorio" a una clase o servicio externo para traducir su interfaz y hacer que encaje bien con lo que espera nuestro sistema.

Decorator: Agregar comportamientos sobre la marcha envolviendo un objeto con otro que tiene la misma interfaz (muy útil para cosas como logs o auditorías).

Repository: Separar el cómo se guardan y leen los datos de las reglas de negocio, así si mañana cambias de archivo de texto a una base de datos, el resto del código ni se entera.

							Código limpio y nomenclatura
Nombres que revelan la intención: Ponerle nombres claros a variables y funciones para que cualquiera entienda qué hacen al leerlos, sin tener que adivinar.

Funciones pequeñas: Trocear la lógica larga en funciones cortas, con una tarea concreta y pocos parámetros.

Manejo claro de errores: Validar bien lo que entra y lanzar excepciones claras cuando algo falla, en lugar de esconder el error o devolver códigos raros.

Comentarios del porqué: Usar los comentarios para explicar decisiones, restricciones o reglas poco obvias, no para repetir lo que ya es evidente leyendo el código.

								Estilos de escritura:

camelCase: palabras pegadas alternando mayúsculas con la primera en minúscula (calcularSalario). Muy común en JS, Java o C#, aunque no se usa en Python.

PascalCase: cada palabra empieza con mayúscula (CalculadoraSalario). En Python es la norma para las clases.

snake_case: todo en minúsculas separado por guiones bajos (calcular_salario). Es el estándar en Python para variables, funciones y módulos.

UPPER_SNAKE_CASE: todo en mayúsculas con guiones bajos (BONO_GERENTE). Se usa por convención para constantes.

kebab-case: minúsculas separadas por guiones medios (reporte-anual). Muy típico en URLs, rutas web o CSS.

							Programación Orientada a Objetos
POO: Una forma de programar que agrupa datos y comportamiento en "objetos".

Clase: El molde o plantilla que define qué datos (atributos) y acciones (métodos) tendrá un tipo de objeto.

Atributo: Un dato que guarda parte del estado de un objeto o de la clase.

Método: Una función que vive dentro de una clase y trabaja con sus datos.

Constructor (__init__): El método que se encarga de preparar todo e inicializar los datos justo cuando creas un objeto nuevo.

Destructor (__del__): Un método para limpiar recursos cuando un objeto se elimina de la memoria; en Python rara vez hace falta usarlo a mano.

Objeto (instancia): El ejemplar concreto que ya existe en memoria, creado a partir de una clase.

Abstracción: Mostrar solo lo que importa de algo y esconder los detalles complicados de cómo funciona por dentro.

Encapsulamiento: Proteger los datos internos de un objeto para controlar cómo se leen o modifican.

Herencia: Crear una clase nueva a partir de otra para reutilizar lo que ya tiene o darle un comportamiento más específico.

Polimorfismo: La capacidad de que distintos objetos respondan a una misma orden o contrato, pero cada uno a su manera.

						Cómo se aplica en gestion_empleados_clas3
Strategy: Viene perfecto en CalculadoraSalario para quitar los if/elif según el cargo ("Gerente", "Desarrollador"), y también en Notificador para poder cambiar de canal de envío sin líos.

Repository: Se aplica en RepositorioEmpleados para mantener el guardado en empleados.txt completamente separado de los cálculos de sueldo.

Responsabilidad única: Sirve para que Empleado, CalculadoraSalario y GeneradorReportes sigan siendo independientes y no se mezclen.

Destructor (aquí no hace falta): No se usa porque Python ya gestiona la memoria por su cuenta y los archivos se manejan de forma segura usando bloques de contexto (with).

							Convenciones en Python
Clases: PascalCase (ej. Empleado, CalculadoraSalario).

Funciones y métodos: snake_case (ej. calcular_salario, notificar_empleado).

Variables y módulos: snake_case (ej. bonificacion, gestion_empleados.py).

Constantes: UPPER_SNAKE_CASE (ej. ARCHIVO_EMPLEADOS).
