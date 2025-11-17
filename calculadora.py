#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Calculadora Simples
Realiza operações básicas: soma, subtração, multiplicação e divisão
"""

def somar(a, b):
    """Soma dois números"""
    return a + b

def subtrair(a, b):
    """Subtrai dois números"""
    return a - b

def multiplicar(a, b):
    """Multiplica dois números"""
    return a * b

def dividir(a, b):
    """Divide dois números"""
    if b == 0:
        return "Erro: Divisão por zero não é permitida!"
    return a / b

def main():
    """Função principal da calculadora"""
    print("=" * 40)
    print("      CALCULADORA SIMPLES")
    print("=" * 40)
    print("\nOperações disponíveis:")
    print("1 - Soma (+)")
    print("2 - Subtração (-)")
    print("3 - Multiplicação (*)")
    print("4 - Divisão (/)")
    print("0 - Sair")
    print("=" * 40)
    
    while True:
        try:
            operacao = input("\nEscolha uma operação (0-4): ").strip()
            
            if operacao == "0":
                print("\nObrigado por usar a calculadora!")
                break
            
            if operacao not in ["1", "2", "3", "4"]:
                print("Opção inválida! Escolha um número de 0 a 4.")
                continue
            
            num1 = float(input("Digite o primeiro número: "))
            num2 = float(input("Digite o segundo número: "))
            
            if operacao == "1":
                resultado = somar(num1, num2)
                print(f"\nResultado: {num1} + {num2} = {resultado}")
            
            elif operacao == "2":
                resultado = subtrair(num1, num2)
                print(f"\nResultado: {num1} - {num2} = {resultado}")
            
            elif operacao == "3":
                resultado = multiplicar(num1, num2)
                print(f"\nResultado: {num1} * {num2} = {resultado}")
            
            elif operacao == "4":
                resultado = dividir(num1, num2)
                print(f"\nResultado: {num1} / {num2} = {resultado}")
            
            print("-" * 40)
        
        except ValueError:
            print("Erro: Por favor, digite apenas números válidos!")
        except KeyboardInterrupt:
            print("\n\nPrograma interrompido pelo usuário.")
            break
        except Exception as e:
            print(f"Erro inesperado: {e}")

if __name__ == "__main__":
    main()

