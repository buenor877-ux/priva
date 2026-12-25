using System.Text.RegularExpressions;

namespace Priva;

/// <summary>Procura e oculta CPF em um texto (RF01 e RF02).</summary>
public static class Cpf
{
    // CPF com pontos e traço, 11 números seguidos, ou 11 números separados por espaços.
    // (?<!\d) e (?!\d): não pode haver outro número colado antes ou depois.
    private static readonly Regex Procura = new(
        @"(?<!\d)(?:\d{3}\.\d{3}\.\d{3}-\d{2}|\d{11}|\d{3} \d{3} \d{3} \d{2})(?!\d)",
        RegexOptions.CultureInvariant, Tempo.Limite);

    /// <summary>Calcula o dígito verificador, dados os 9 ou 10 primeiros números.</summary>
    internal static int CalcularDigito(string numeros, int pesoInicial)
    {
        int soma = 0;
        int peso = pesoInicial;
        foreach (char numero in numeros)
        {
            soma += (int)char.GetNumericValue(numero) * peso;
            peso--;
        }

        int resto = soma % 11;
        return resto < 2 ? 0 : 11 - resto;
    }

    /// <summary>Diz se os 2 últimos dígitos batem com a conta. Recebe só os 11 números.</summary>
    public static bool Valido(string numeros)
    {
        if (numeros.Length != 11 || !numeros.All(char.IsDigit))
        {
            return false;
        }

        // Todos os números iguais passam na conta, mas não são CPF.
        if (numeros.All(c => c == numeros[0]))
        {
            return false;
        }

        int primeiro = CalcularDigito(numeros[..9], 10);
        int segundo = CalcularDigito(numeros[..10], 11);
        return numeros.EndsWith($"{primeiro}{segundo}", StringComparison.Ordinal);
    }

    /// <summary>Troca cada CPF do texto por [CPF], ou por [NUMERO] quando o dígito não bate.</summary>
    public static string Ocultar(string texto, string? chave = null) =>
        Procura.Replace(texto, achado =>
        {
            string trecho = achado.Value;
            string numeros = trecho.Replace(".", "").Replace("-", "").Replace(" ", "");

            // Com pontos e traço é sempre [CPF], mesmo com o dígito errado (ADR 0002).
            if (trecho.Contains('.') || Valido(numeros))
            {
                return Codigo.Rotulo("CPF", numeros, chave);
            }

            return Codigo.Rotulo("NUMERO", numeros, chave);
        });
}
