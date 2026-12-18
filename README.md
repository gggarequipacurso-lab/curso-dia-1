# Día 1 · Python aplicado I: entorno y lenguaje

Programa **Desarrollo de Agentes de IA y Automatización Inteligente** · Caja Arequipa

Hoy montamos juntos, desde cero, el entorno con el que trabajaremos todo el programa y sentamos las bases de Python.

## Qué hay en este repositorio

| Archivo | Qué es |
|---|---|
| `cuaderno/codigo_sesion01.ipynb` | Todo el código de las diapositivas, listo para ejecutar, y la práctica con celdas para resolverla |
| `practica/finanzas.py` | Solución de la práctica: `tem_desde_tea`, `calcular_cuota` y el reto del cronograma |
| `practica/pruebas.py` | Las pruebas con `assert` (ejecuta `python pruebas.py` dentro de `practica/`) |
| `requirements_ejemplo.txt` | Ejemplo de requirements.txt escrito a mano, con versiones fijadas y comentarios |

> Este repositorio es de consulta. Tu trabajo lo haces en **tu propia carpeta**, creada desde cero en clase.

## El entorno, paso a paso (Windows)

**1 · Python 3.12**
```
py -0p
py -3.12 --version
```
Si `python` abre la Microsoft Store: Configuración > Aplicaciones > Configuración avanzada > Alias de ejecución de aplicaciones > desactiva `python.exe` y `python3.exe`. Si no tienes la 3.12: python.org (marca "Add python.exe to PATH") o `winget install Python.Python.3.12`.

**2 · VS Code y Git**
```
code --install-extension ms-python.python
code --install-extension ms-toolsai.jupyter
git config --global user.name "Tu Nombre"
git config --global user.email "tu.correo@dominio"
git config --global core.autocrlf true
```

**3 · Tu carpeta y tu entorno virtual**
```
mkdir C:\cursos\curso-agentes
cd C:\cursos\curso-agentes
code .
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```
Si PowerShell dice que la ejecución de scripts está deshabilitada: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, o usa la terminal cmd con `.venv\Scripts\activate.bat`.

**4 · Paquetes, requirements.txt y .env** (con el prompt empezando por `(.venv)`)
```
python -m pip install --upgrade pip
python -m pip install jupyter ipykernel python-dotenv
python -m pip freeze > requirements.txt
Set-Content .env "CAJA_ENTORNO=laboratorio"
Set-Content .gitignore ".env", ".venv/", "__pycache__/"
```
`pip freeze` lista todo lo instalado, dependencias incluidas (casi 100 líneas). Compáralo con `requirements_ejemplo.txt`, que solo recoge lo que usas directamente, con comentarios: es la forma habitual de mantener la lista a mano.

**4b · Que VS Code use siempre tu `.venv`** (con el `.venv` activado)
```
python -m ipykernel install --user --name curso-agentes --display-name "Curso agentes (.venv)"
jupyter kernelspec list      # debe salir curso-agentes
```
Después, en VS Code: `Ctrl+Mayús+P` > *Python: Select Interpreter* > elige el `.venv` (Python 3.12.x) de tu carpeta. Así la terminal y los cuadernos usan siempre el Python del curso, aunque tengas otros instalados.

**5 · Tu primer cuaderno y tu primer commit**
- En VS Code: `Ctrl+Mayús+P` > *Create: New Jupyter Notebook*, guárdalo como `sesion01.ipynb` y elige el kernel **Curso agentes (.venv)** (*Select Kernel* > *Jupyter Kernel*).
- Después, en la terminal:
```
git init
git status        # .env y .venv NO deben aparecer
git add .
git commit -m "Sesión 1: entorno y primer cuaderno"
```

### Errores típicos
| Síntoma | Arreglo |
|---|---|
| `python` abre la Microsoft Store | Quita el alias; instala 3.12 desde python.org o winget |
| La ejecución de scripts está deshabilitada | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, o cmd |
| pip falla con SSL, proxy o timeout | `pip --proxy http://proxy:puerto`; el certificado te lo da TI |
| `ModuleNotFoundError` en el cuaderno | Kernel equivocado: *Select Kernel* > *Jupyter Kernel* > **Curso agentes (.venv)** |
| VS Code pide instalar `ipykernel` en «Python 3.1x» (*Running cells with … requires the ipykernel package*) | No instales nada: está usando otro Python. Pulsa el nombre del kernel (arriba a la derecha) > *Select Another Kernel* > *Jupyter Kernel* > **Curso agentes (.venv)** (o *Python Environments* > `.venv`) |
| `git` no se reconoce | Instala Git for Windows y abre una terminal nueva |
| pip instala pero no aparece | Usa `python -m pip` con el `.venv` activado |

### Checklist: entorno listo
- [ ] `py -3.12 --version` responde Python 3.12.x
- [ ] La terminal muestra `(.venv)` al principio del prompt
- [ ] `python -m pip list` muestra jupyter y python-dotenv, y existe `requirements.txt`
- [ ] `sesion01.ipynb` usa el kernel `.venv` y su primera celda imprime `laboratorio`
- [ ] Existen `.env` y `.gitignore`, y `git status` no muestra `.env` ni `.venv`
- [ ] Tu primer commit está hecho (`git log` lo muestra)

## Práctica (25 min): tu primer módulo financiero
En tu carpeta, crea `finanzas.py` con:
1. `tem_desde_tea(tea: float) -> float`: tasa efectiva mensual a partir de la anual, `(1 + tea) ** (1/12) - 1`.
2. `calcular_cuota(monto: float, tea: float, plazo: int) -> float`: cuota fija del sistema francés, `monto · i / (1 - (1 + i) ** -plazo)` con `i` la TEM, redondeada a 2 decimales. Lanza `ValueError` si el monto o el plazo no son positivos.
3. Pruébalo con `assert` (por ejemplo, S/ 8,000 a 12 meses al 28 % TEA da S/ 760.13).
4. Guarda tu trabajo: `git add` y `git commit`.

**Reto opcional:** una tabla de amortización con una fila por cuota (interés, amortización y saldo).

Todos los datos del curso son sintéticos.
