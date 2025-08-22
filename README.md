# Sistema de Realidad Virtual para personas con discapacidad motora

Este proyecto es una simulación básica de ejercicios de rehabilitación motora, pensado para ser ampliado en el futuro con integración de hardware de realidad virtual.

## Estructura del proyecto

```
TESIS II- Proyecto/
├── main.py                    # Aplicación de escritorio (tkinter)
├── app.py                     # Aplicación web (Flask)
├── modules/                   # Módulos del sistema
│   ├── usuarios.py           # Gestión de pacientes y autenticación
│   └── ejercicios.py         # Lógica de ejercicios de rehabilitación
├── templates/                 # Plantillas HTML para el frontend web
│   ├── base.html             # Template base con Bootstrap
│   ├── index.html            # Página principal
│   ├── registro.html         # Página de registro
│   ├── login.html            # Página de inicio de sesión
│   ├── dashboard.html        # Dashboard del paciente
│   ├── ejercicio.html        # Página de ejercicios interactivos
│   └── terapia_ocupacional.html # Página de terapia ocupacional
├── data/                     # Datos del sistema
│   └── pacientes/           # Carpeta especial para pacientes
│       ├── pacientes.json   # Base de datos de pacientes registrados
│       └── historial/       # Historial de ejercicios por paciente
│           └── *.json       # Archivos de historial individual
├── requirements.txt          # Dependencias del proyecto
└── README.md               # Este archivo
```

## Características

- **Registro de pacientes**: Sistema de registro e inicio de sesión
- **Ejercicios de rehabilitación**: Simulación de ejercicios motores
- **Historial personalizado**: Seguimiento del progreso por paciente
- **Interfaz gráfica**: Interfaz intuitiva con tkinter
- **Frontend web**: Interfaz web moderna con Flask y Bootstrap
- **Ejercicios interactivos**: Juegos con HTML5 Canvas
- **Terapia ocupacional**: Ejercicios específicos para actividades diarias

## Ejecución

### Aplicación de Escritorio

1. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```
2. Ejecuta el sistema de escritorio:
   ```
   python main.py
   ```

### Aplicación Web

1. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```
2. Ejecuta el servidor web:
   ```
   python app.py
   ```
3. Abre tu navegador y ve a: `http://localhost:5000`

## Características del Frontend Web

### 🎨 Diseño Moderno

- Interfaz responsive con Bootstrap 5
- Diseño limpio y profesional
- Iconos de Font Awesome
- Paleta de colores consistente

### 🎮 Ejercicios Interactivos

- **Nivel 1**: Objetivo estático - Ideal para principiantes
- **Nivel 2**: Objetivo en movimiento lento - Nivel intermedio
- **Nivel 3**: Objetivo en movimiento rápido - Nivel avanzado
- **Terapia Ocupacional**: Ejercicios específicos para actividades diarias

### 📊 Dashboard Intuitivo

- Estadísticas en tiempo real
- Progreso visual del paciente
- Historial de actividades recientes
- Gráficos de rendimiento

### 🔐 Sistema de Autenticación

- Registro de pacientes seguro
- Inicio de sesión con validación
- Sesiones persistentes
- Protección de rutas

## Organización de datos

- Los pacientes se almacenan en `data/pacientes/pacientes.json`
- El historial de cada paciente se guarda en `data/pacientes/historial/`
- Cada paciente tiene su propio archivo de historial con formato: `nombre_edad.json`

## Tecnologías Utilizadas

### Backend

- **Python**: Lenguaje principal
- **Flask**: Framework web
- **JSON**: Almacenamiento de datos
- **Sesiones**: Gestión de usuarios

### Frontend

- **HTML5**: Estructura de páginas
- **CSS3**: Estilos y animaciones
- **JavaScript**: Interactividad
- **Bootstrap 5**: Framework CSS
- **Canvas API**: Juegos interactivos

### Ejercicios

- **Canvas HTML5**: Juegos de precisión
- **Drag & Drop**: Ejercicios de terapia ocupacional
- **Eventos de mouse**: Interacción del usuario
- **Animaciones**: Feedback visual

## Rutas de la Aplicación Web

- `/` - Página principal
- `/registro` - Registro de pacientes
- `/login` - Inicio de sesión
- `/dashboard` - Dashboard del paciente
- `/ejercicio/<nivel>` - Ejercicios interactivos
- `/terapia_ocupacional` - Terapia ocupacional
- `/logout` - Cerrar sesión

## API Endpoints

- `POST /registro` - Registrar nuevo paciente
- `POST /login` - Iniciar sesión
- `POST /api/registrar_resultado` - Registrar resultado de ejercicio
- `GET /api/historial` - Obtener historial del paciente
