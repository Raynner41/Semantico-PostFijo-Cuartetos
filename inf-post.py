def infijo_a_postfijo(expresion):
    # Definición de precedencias (a mayor valor, mayor prioridad)
    precedencia = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    asociatividad_derecha = {'^'}
    pila = [] # Almacena operadores y paréntesis
    salida = [] # Resultado en notación postfijo
    # Remover espacios en blanco para procesar caracteres limpios
    tokens = expresion.replace(" ", "")
    for token in tokens:
        # Caso 1: El token es un operando (Letra o Número)
        if token.isalnum():
            salida.append(token)
        # Caso 2: Paréntesis de apertura
        elif token == '(':
            pila.append(token)
        # Caso 3: Paréntesis de cierre
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            if pila and pila[-1] == '(':
                pila.pop() # Eliminar el '(' residual

        # Caso 4: El token es un operador
        elif token in precedencia:
            while (pila and pila[-1] != '(' and 
                   (precedencia[pila[-1]] > precedencia[token] or 
                    (precedencia[pila[-1]] == precedencia[token] and 
                     token not in asociatividad_derecha))):
                salida.append(pila.pop())
        pila.append(token)
        
    # Vaciar los elementos restantes de la pila
    while pila:
        salida.append(pila.pop())
    
    return "".join(salida)

def post_cuartetos(tokens_postfijo):
    pila_operandos = [] # A, B, etc
    cuartetos = [] # Resultados 
    cont = 1
    operadores = {'+', '-', '*', '/', '^'}
    for token in tokens_postfijo:
        
        if token.isalnum():
            pila_operandos.append(token)
        
        elif token in operadores:
            op1 = pila_operandos.pop()
            op2 = pila_operandos.pop()
            resultado = f"R{cont}"
            cont += 1 

            cuartetos.append((token, op2, op1, resultado))
            pila_operandos.append(resultado)
        
        return cuartetos

def ver_cuartetos(cuarteto):
    print(f"{'#':<4} | {'Operador':<10} | {'Operando 1':<10} | {'Operando 2':<10} | {'Resultado':<10}")    
    for i, (op, op1, op2, res) in enumerate(cuarteto, start = 1):
        print(f"{'i':<4} | {'op':<10} | {'op1':<10} | {'op2':<10} | {'res':<10}")    
    

# Pruebas de ejecución
if __name__ == "__main__":
    ejemplo = "A + B * C ^ D - E"
    tokens_post = infijo_a_postfijo(ejemplo)
    cadena_post = "".join(tokens_post)
    
    print(f"Infijo: {ejemplo}")
    print(f"Postfijo: {cadena_post}")
    cuartetos = post_cuartetos(tokens_post)
    ver_cuartetos(cuartetos)

