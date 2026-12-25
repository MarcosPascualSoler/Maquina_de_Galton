# Máquina de Galton

Laboratorio visual de probabilidad para explorar la distribución binomial mediante bolas animadas. Las bolas rebotan por un tablero triangular y se acumulan en compartimentos cuya altura representa la frecuencia relativa.

## Publicación

1. Crea un repositorio en https://github.com/new, por ejemplo `maquina-de-galton`.
2. Descomprime el ZIP y sube todos los archivos a la raíz del repositorio. Los archivos `app.py`, `galton.html` y `requirements.txt` deben estar al mismo nivel. La carpeta opcional `.streamlit` incluye el tema oscuro.
3. Pulsa **Commit changes**.
4. Abre https://share.streamlit.io/, accede con tu cuenta de GitHub y crea una aplicación.
5. Selecciona tu repositorio, la rama (normalmente `main`) y como archivo principal `app.py`. Selecciona Python 3.12 en las opciones avanzadas si es necesario.
6. Pulsa **Deploy**.

No requiere cuenta adicional ni Secrets. Cada navegador simula su propio experimento.

## Funciones

- Cambia de 4 a 24 filas y la probabilidad p de desviarse a la derecha (0 a 1).
- Lanza una bola, 100, 1.000, 10.000 o cualquier cantidad entre 1 y 100.000.
- En **animación completa**, todas las bolas recorren el tablero. La velocidad se regula en tiempo real (0,25× a 5×).
- En **masiva**, se animan hasta 120 bolas representativas y el resto se genera de manera independiente. Las estadísticas incluyen todas las bolas simuladas.
- Pausa, reanuda, detén o reinicia. Al detener se mantienen las bolas que ya se contabilizaron.
- Superpone las probabilidades binomiales exactas y, opcionalmente, una aproximación normal con corrección de continuidad.
- Consulta las frecuencias, la media, la varianza y la desviación típica experimentales y teóricas.
- Descarga los datos de frecuencias en CSV.

Cambiar el número de filas o la probabilidad reinicia la muestra para evitar mezclar experimentos con parámetros diferentes. Las estadísticas también se reinician al recargar la página.

## Modelo matemático

Cada bola realiza n ensayos de Bernoulli independientes y la variable X cuenta el número de desviaciones a la derecha. X~Bin(n,p), E(X)=np y Var(X)=np(1-p). La varianza experimental se calcula con divisor N. La forma de cada trayectoria se calcula a partir de las decisiones aleatorias; las animaciones ilustran el modelo probabilístico y no simulan colisiones físicas entre bolas.

La curva binomial une los puntos de masa de probabilidad. La comparación normal utiliza las probabilidades agrupadas en intervalos [k-0,5;k+0,5]. No se dibuja si p es 0 o 1, y se indica si no se cumplen las condiciones orientativas np≥5 y n(1-p)≥5.

## Ejecución local

Con Python 3.11 o 3.12:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

También se puede abrir `galton.html` directamente con un navegador moderno, sin instalar dependencias. La interfaz utiliza HTML, CSS, JavaScript y Canvas; no necesita servicios ni recursos remotos.
