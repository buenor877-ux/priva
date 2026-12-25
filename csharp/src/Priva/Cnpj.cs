using System.Text.RegularExpressions;

namespace Priva;

/// <summary>Procura e oculta CNPJ em um texto, inclusive o CNPJ com letras (RF03).</summary>
public static class Cnpj
{
    // Os 12 primeiros caracteres podem ser números ou letras maiúsculas; os 2 últimos são números.
    private const string Caractere = "[0-9A-Z]";

    private static readonly Regex Procura = new(
        $@"(?<![0-9A-Za-z])(?:{Caractere}{{2}}\.{Caractere}{{3}}\.{Caractere}{{3}}/{Caractere}{{4}}-\d{{2}}|\d{{14}}|{Caractere}{{12}}\d{{2}})(?![0-9A-Za-z])",
        RegexOptions.CultureInvariant, Tempo.Limite);

    private static readonly Regex FormatoSemPontuacao = new(
        $@"\A{Caractere}{{12}}\d{{2}}\z", RegexOptions.CultureInvariant, Tempo.Limite);

    // A palavra "cnpj" logo antes do valor: "CNPJ 12ABC...", "cnpj: ...", "'cnpj': '...'".
    private static readonly Regex ContextoCnpj = new(
        @"(?<![A-Za-z])cnpj[""']?[ \t]*(?:[:=][ \t]*)?[""']?$",
        RegexOptions.IgnoreCase | RegexOptions.CultureInvariant, Tempo.Limite);

    private static readonly int[] PesosPrimeiroDigito = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2];
    private static readonly int[] PesosSegundoDigito = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2];

    /// <summary>Valor de um caractere na conta: código menos 48. "0" vale 0, "A" vale 17.</summary>
    private static int Valor(char caractere) => caractere - 48;

    internal static int CalcularDigito(string caracteres, int[] pesos)
    {
        int soma = 0;
        for (int i = 0; i < pesos.Length; i++)
        {
            soma += Valor(caracteres[i]) * pesos[i];
        }

        int resto = soma % 11;
        return resto < 2 ? 0 : 11 - resto;
    }

    /// <summary>Diz se os 2 últimos dígitos batem com a conta. Recebe só os 14 caracteres.</summary>
    public static bool Valido(string caracteres)
    {
        if (!FormatoSemPontuacao.IsMatch(caracteres))
        {
            return false;
        }

        // Todos os caracteres iguais não são CNPJ.
        if (caracteres.All(c => c == caracteres[0]))
        {
            return false;
        }

        int primeiro = CalcularDigito(caracteres[..12], PesosPrimeiroDigito);
        int segundo = CalcularDigito(caracteres[..13], PesosSegundoDigito);
        return caracteres.EndsWith($"{primeiro}{segundo}", StringComparison.Ordinal);
    }

    /// <summary>Troca cada CNPJ do texto por [CNPJ] (ADR 0004 e 0007).</summary>
    public static string Ocultar(string texto, string? chave = null) =>
        Procura.Replace(texto, achado =>
        {
            string trecho = achado.Value;
            string caracteres = trecho.Replace(".", "").Replace("/", "").Replace("-", "");

            // Com pontuação é sempre [CNPJ], mesmo com o dígito errado, como no CPF.
            if (trecho.Contains('.') || Valido(trecho))
            {
                return Codigo.Rotulo("CNPJ", caracteres, chave);
            }

            // 14 números com o dígito errado: segue a regra dos números (ADR 0002).
            if (trecho.All(char.IsDigit))
            {
                return Codigo.Rotulo("NUMERO", trecho, chave);
            }

            // Com letras e o dígito errado, só oculta se o texto diz que é um CNPJ (ADR 0007).
            int inicio = achado.Index;
            string antes = texto[..inicio];
            Match contexto = ContextoCnpj.Match(antes, Math.Max(0, inicio - 20));
            if (contexto.Success)
            {
                return Codigo.Rotulo("CNPJ", trecho, chave);
            }

            // Sem a palavra, é mais provável ser um código qualquer.
            return trecho;
        });
}
