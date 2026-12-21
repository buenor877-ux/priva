using System.Security.Cryptography;
using System.Text;

namespace Priva;

/// <summary>
/// Código estável (RF08): com a chave secreta, o mesmo dado vira sempre o mesmo código.
/// A chave vem da variável de ambiente PRIVA_CHAVE (ADR 0003). O cálculo está no ADR 0006.
/// </summary>
public static class Codigo
{
    public const string VariavelDaChave = "PRIVA_CHAVE";

    /// <summary>Chave menor que isto é recusada.</summary>
    public const int TamanhoMinimoDaChave = 32;

    /// <summary>Quantos caracteres do cálculo aparecem no log.</summary>
    public const int TamanhoDoCodigo = 8;

    /// <summary>Devolve a chave do ambiente, ou null se não há chave ou se ela é curta demais.</summary>
    public static string? LerChave()
    {
        string chave = (Environment.GetEnvironmentVariable(VariavelDaChave) ?? "").Trim();
        return TamanhoEmCaracteres(chave) < TamanhoMinimoDaChave ? null : chave;
    }

    /// <summary>Texto de aviso quando há uma chave, mas ela foi recusada. Nunca mostra a chave.</summary>
    public static string? AvisoDeChaveCurta()
    {
        string chave = (Environment.GetEnvironmentVariable(VariavelDaChave) ?? "").Trim();
        if (chave.Length == 0 || TamanhoEmCaracteres(chave) >= TamanhoMinimoDaChave)
        {
            return null;
        }

        return $"Priva: {VariavelDaChave} tem menos de {TamanhoMinimoDaChave} caracteres e foi ignorada. "
            + "Os dados continuam ocultados, sem código.";
    }

    /// <summary>
    /// Texto que entra no lugar do dado: [CPF] sem chave, [CPF:1a2b3c4d] com chave.
    /// O dado já deve vir padronizado (sem pontuação). O tipo entra na conta.
    /// </summary>
    internal static string Rotulo(string tipo, string dado, string? chave)
    {
        if (string.IsNullOrEmpty(chave))
        {
            return $"[{tipo}]";
        }

        byte[] resultado = HMACSHA256.HashData(Encoding.UTF8.GetBytes(chave), Encoding.UTF8.GetBytes($"{tipo}:{dado}"));
        string hexadecimal = Convert.ToHexString(resultado).ToLowerInvariant();
        return $"[{tipo}:{hexadecimal[..TamanhoDoCodigo]}]";
    }

    // O Python conta caracteres (pontos de código), não unidades UTF-16.
    private static int TamanhoEmCaracteres(string texto) => texto.EnumerateRunes().Count();
}
