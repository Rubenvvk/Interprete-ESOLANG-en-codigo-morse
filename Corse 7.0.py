import sys
import math

# ==========================================
#               EL DICCIONARIO
# ==========================================
MORSE_A_TEXTO = {
    '.-': 'A', '-...': 'B', '-.-.': 'C', '-..': 'D', '.': 'E',
    '..-.': 'F', '--.': 'G', '....': 'H', '..': 'I', '.---': 'J',
    '-.-': 'K', '.-..': 'L', '--': 'M', '-.': 'N', '---': 'O',
    '.--.': 'P', '--.-': 'Q', '.-.': 'R', '...': 'S', '-': 'T',
    '..-': 'U', '...-': 'V', '.--': 'W', '-..-': 'X', '-.--': 'Y',
    '--..': 'Z', '-----': '0', '.----': '1', '..---': '2', '...--': '3',
    '....-': '4', '.....': '5', '-....': '6', '--...': '7', '---..': '8',
    '----.': '9', 
    '-.-.-.': ';',   # Separador de instrucciones
    '--..--': ','
}

# Puede usar https://morsecodetranslator.com/es/ para traducir las instrucciones a morse

TEXTO_A_MORSE = {v: k for k, v in MORSE_A_TEXTO.items()} #Le da la vuelta al diccionario de morse a texto
memoria = {} 

# ==========================================
#               HERRAMIENTAS
# ==========================================

def es_numero(s):
    try:
        int(s)
        return True
    except ValueError:
        return False

def morse_a_texto(cadena_morse):
    letras = cadena_morse.split(' ')
    return "".join([MORSE_A_TEXTO.get(l, '?') for l in letras])

def texto_a_morse(texto):
    res = []
    # Convertimos a string por seguridad y a mayúsculas para el diccionario
    for letra in str(texto).upper(): 
        res.append(TEXTO_A_MORSE.get(letra, '?'))
    return " ".join(res)

def dividir_cadena(texto, n):
    try:
        n = int(n)
        if n <= 0: return texto
        largo = len(texto)
        paso = math.ceil(largo / n)
        res = [texto[i:i+paso] for i in range(0, largo, paso)]# Sabe cuanto mide cada corte
        return ",".join(res)
    except:
        return texto

# ==========================================
#                  INTERPRETE
# ==========================================
def interpretar(linea_morse):
    instrucciones = linea_morse.strip().split('-.-.-.')

    for instr in instrucciones:
        if not instr.strip(): continue 

        # Separamos argumentos con /
        raw_tokens = instr.strip().split('/')
        tokens = [morse_a_texto(t.strip()) for t in raw_tokens if t.strip()]

        if not tokens: continue
        comando = tokens[0]

        # ----------------------------------
        # COMANDO: DEF (Definir variable)
        # Uso: DEF / TIPO / NOMBRE / VALOR
        # ----------------------------------
        if comando == "DEF":
            if len(tokens) >= 4:
                tipo = tokens[1]   # Num o Char
                nombre = tokens[2]
                valor = tokens[3]
                
                # Si el tipo es NUM, lo guardamos como entero
                if tipo == "NUM" and es_numero(valor):
                    memoria[nombre] = int(valor)
                else:
                    memoria[nombre] = valor 

        # ----------------------------------
        # COMANDO: ADD (Suma o Concatena)
        # Uso: ADD / DESTINO / VAR1 / VAR2
        # ----------------------------------
        elif comando == "ADD": 
            if len(tokens) >= 4:
                dest = tokens[1]
                v1 = memoria.get(tokens[2], tokens[2])
                v2 = memoria.get(tokens[3], tokens[3])
                
                # Si ambos son numeros, suma. Si no los hace texto.
                if isinstance(v1, int) and isinstance(v2, int):
                    memoria[dest] = v1 + v2
                else:
                    memoria[dest] = str(v1) + str(v2)

        # --------------------------
        # COMANDO: DUP (Duplicar)
        # --------------------------
        elif comando == "DUP":
            if len(tokens) >= 4:
                dest = tokens[1]
                fuente = memoria.get(tokens[2], tokens[2])
                veces = int(tokens[3]) if es_numero(tokens[3]) else 1
                memoria[dest] = str(fuente) * veces

        # ----------------------------------
        # COMANDO: REM (Eliminar caracter)
        # ----------------------------------
        elif comando == "REM":
            if len(tokens) >= 4:
                dest = tokens[1]
                char_a_borrar = tokens[2]
                fuente = memoria.get(tokens[3], tokens[3])
                memoria[dest] = str(fuente).replace(char_a_borrar, "")

        # ----------------------------------
        # COMANDO: DIV (Dividir en partes)
        # ----------------------------------
        elif comando == "DIV":
             if len(tokens) >= 4:
                dest = tokens[1]
                fuente = memoria.get(tokens[2], tokens[2])
                partes = tokens[3]
                memoria[dest] = dividir_cadena(str(fuente), partes)

        # ---------------------
        # COMANDO: PRT (Print)
        # ---------------------
        elif comando == "PRT":
            if len(tokens) >= 2:
                val = tokens[1]
                contenido = memoria.get(val, val)
                # Imprime el resultado final en Morse y texto
                print(f"{texto_a_morse(contenido)} ({contenido})")

# Menu
print("==========================================")
print("           LENGUAJE  C O R S E(v.7)       ")
print("==========================================")
print(" SINTAXIS:")
print("  • Separa tus argumentos con:  /")
print("  • Fin de instrucción:   -.-.-.  (;)")
print("------------------------------------------")
print(" COMANDOS DISPONIBLES:\n")
print(" 1. DEF (Definir variable)")
print("    Uso: DEF / TIPO / NOMBRE / VALOR")
print("    Tipos: NUM (para números), CHAR (para texto)\n")
print(" 2. ADD (Sumar o Concatenar)")
print("    Uso: ADD / DESTINO / VAR1 / VAR2\n")

print(" 3. DUP (Duplicar texto)")
print("    Uso: DUP / DESTINO / VAR_ORIGEN / VECES\n")    # DUPLICAR -> Destino   origen     veces

print(" 4. REM (Remover carácter)")
print("    Uso: REM / DESTINO / CARACTER / VAR_ORIGEN\n") # REMOVER  -> Destino   caracter   origen

print(" 5. DIV (Dividir cadena)")
print("    Uso: DIV / DESTINO / VAR_ORIGEN / PARTES\n")   # DIVIDIR  -> Destino   origen     veces

print(" 6. PRT (Imprimir resultado)")
print("    Uso: PRT / VARIABLE")
print("==========================================")

# ==================
# BUCLE PRINCIPAL
# ==================
while True:
    try:
        entrada = input("> ")
        if entrada == "EXIT": break # Puedes escribir EXIT normal para salir
        interpretar(entrada)
    except Exception:
        pass # Si falla, no dice nada