using System.Runtime.CompilerServices;

[assembly: CollectionBehavior(DisableTestParallelization = true)]

namespace Priva.Tests;

/// <summary>Os testes não dependem da PRIVA_CHAVE que existir no computador de quem roda.</summary>
internal static class SemChave
{
    [ModuleInitializer]
    internal static void Iniciar() => Environment.SetEnvironmentVariable(Codigo.VariavelDaChave, null);
}
