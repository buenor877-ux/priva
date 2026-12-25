using System.Text.RegularExpressions;

namespace Priva;

/// <summary>Procura e oculta telefone em um texto (RF05).</summary>
public static class Telefone
{
    private const string Pais = @"(?:\+55\s?)?";
    private const string Ddd = @"(?:\(\d{2}\)\s?|\d{2}\s)";
    private const string Numero = @"(?:9\d{4}-?\d{4}|[2-5]\d{3}-?\d{4})";
    private const string CelularSemDdd = @"9\d{4}-\d{4}";

    private static readonly Regex Procura = new(
        $@"(?<![\d+])(?:{Pais}{Ddd}{Numero}|{CelularSemDdd})(?!\d)", RegexOptions.CultureInvariant, Tempo.Limite);

    // Fixo sem DDD parece qualquer número: só é ocultado logo depois de uma destas palavras (ADR 0007).
    private static readonly Regex FixoComContexto = new(
        @"(?<antes>(?<![A-Za-z])(?:telefone|tel|fone|celular|phone)[""']?\.?[ \t]*(?:[:=][ \t]*)?[""']?)"
        + @"(?<fixo>[2-5]\d{3}-?\d{4})(?![\d-])",
        RegexOptions.IgnoreCase | RegexOptions.CultureInvariant, Tempo.Limite);

    /// <summary>"(45) 99999-0000" e "+55 45 99999-0000" viram "45999990000".</summary>
    internal static string SoNumerosSemPais(string telefone)
    {
        string numeros = new(telefone.Where(char.IsDigit).ToArray());

        // 12 ou 13 números começando com 55 trazem o código do país (55 também é um DDD).
        if (numeros.Length is 12 or 13 && numeros.StartsWith("55", StringComparison.Ordinal))
        {
            return numeros[2..];
        }

        return numeros;
    }

    /// <summary>Troca cada telefone do texto por [TELEFONE].</summary>
    public static string Ocultar(string texto, string? chave = null)
    {
        texto = Procura.Replace(texto, achado => Codigo.Rotulo("TELEFONE", SoNumerosSemPais(achado.Value), chave));

        return FixoComContexto.Replace(texto, achado =>
            achado.Groups["antes"].Value + Codigo.Rotulo("TELEFONE", SoNumerosSemPais(achado.Groups["fixo"].Value), chave));
    }
}
