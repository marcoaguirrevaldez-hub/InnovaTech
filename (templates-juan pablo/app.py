#import os
#from flask import Flask, render_template, request
#from supabase import create_client, Client
#from supabase import create_client, Client
#from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

app = Flask(__name__)

# Recuperación de credenciales del entorno
url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

# Inicializacion del cliente de Supabase
supabase: Client = create_client(url, key)

@app.route('/', methods=['GET']
def guardar():
try:
       # 1. Obtención de datos del formulario HTML
       nombre_completo = request.form.get('nickname_cliente')
       id = request.form.get('id_producto')
       edad_texto = request.form.get('edad_cliente')
       precio = request.form.get('precio_productos')
       cantidad = request.form.get('cantidad_producto')

# 2. Conversion explícita de tipos de datos (Casting)
# Convertir la edad enviada como texto a número entero
        edad_entero = int(edad_texto)
        
        # El checkbox envía 'si' si está marcado, o None si no lo está
        acepta_reglamento_bool = True if acepta_reglamento_valor == "si" else False

        # 3. Construcción del diccionario (Llaves deben coincidir exactamente con Supabase)
        datos = 
           "nombre_completo": nombre_cliente,
           "correo_electronico": correo_cliente,
           "edad": id_edad,
           "motivo_visita": motivo_visita,
           "acepta_reglamento": acepta_reglamento_bool


        # 4. Inserción de datos en la tabla de Supabase
        respuesta = supabase.table('registros_visitantes').insert(datos).execute()

        # Retornar vista con mensaje de éxito
        return render_template('index.html', mensaje="¡Registro guardado exitosamente en Supabase!", error=False)

    except Exception as e:
        # Captura de errores y despliegue en la interfaz
        return render_template('index.html', mensaje=f"Error al guardar: {str(e)}", error=True)

if __name__ == '__main__':
    # Configuración del servidor para entorno Codespaces (host 0.0.0.0 es indispensable)
    app.run(host='0.0.0.0', port=5000, debug=True)

        


  
  

           





