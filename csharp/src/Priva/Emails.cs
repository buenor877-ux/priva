using System.Text.RegularExpressions;

namespace Priva;

/// <summary>Procura e oculta e-mail em um texto (RF04).</summary>
public static class Emails
{
    private static readonly Regex Procura = new(
        @"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}",
        RegexOptions.CultureInvariant, Tempo.Limite);

    /// <summary>Troca cada e-mail do texto por [EMAIL].</summary>
    public static string Ocultar(string texto, string? chave = null) =>
        // maiúsculas e minúsculas são o mesmo e-mail
        Procura.Replace(texto, achado => Codigo.Rotulo("EMAIL", achado.Value.ToLowerInvariant(), chave));
}
