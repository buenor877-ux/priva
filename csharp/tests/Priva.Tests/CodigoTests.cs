namespace Priva.Tests;

/// <summary>Código estável (RF08 e RNF05), com a chave de teste de casos/codigo.json.</summary>
public class CodigoTests
{
    private static readonly string Chave = Casos.Carregar("codigo").Texto("chave_de_teste");

    public static TheoryData<string, string, string> ComChave => Casos.EntradaEsperado("codigo", "com_chave");

    [Theory, MemberData(nameof(ComChave))]
    public void ComChaveDeTeste(string descricao, string entrada, string esperado)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Nucleo.Ocultar(entrada, null, null, Chave));
    }

    [Fact]
    public void ComAChaveNoAmbienteOResultadoEOMesmo()
    {
        Environment.SetEnvironmentVariable(Codigo.VariavelDaChave, Chave);
        try
        {
            Assert.Equal("CPF [CPF:48a522a8]", Nucleo.Ocultar("CPF 123.456.789-09"));
        }
        finally
        {
            Environment.SetEnvironmentVariable(Codigo.VariavelDaChave, null);
        }
    }

    [Fact]
    public void SemChaveNaoHaCodigo() => Assert.Equal("CPF [CPF]", Nucleo.Ocultar("CPF 123.456.789-09"));

    [Fact]
    public void OutraChaveGeraOutroCodigo() =>
        Assert.NotEqual(Codigo.Rotulo("CPF", "12345678909", Chave), Codigo.Rotulo("CPF", "12345678909", new string('x', 32)));

    [Fact]
    public void ChaveNoTamanhoMinimoEAceita()
    {
        Environment.SetEnvironmentVariable(Codigo.VariavelDaChave, new string('a', Codigo.TamanhoMinimoDaChave));
        try
        {
            Assert.Equal(new string('a', 32), Codigo.LerChave());
            Assert.Null(Codigo.AvisoDeChaveCurta());
        }
        finally
        {
            Environment.SetEnvironmentVariable(Codigo.VariavelDaChave, null);
        }
    }

    [Fact]
    public void ChaveCurtaERecusadaComAvisoQueNaoMostraAChave()
    {
        Environment.SetEnvironmentVariable(Codigo.VariavelDaChave, "segredo-curto");
        try
        {
            Assert.Null(Codigo.LerChave());
            Assert.Equal("[CPF]", Nucleo.Ocultar("123.456.789-09"));

            string? aviso = Codigo.AvisoDeChaveCurta();
            Assert.NotNull(aviso);
            Assert.DoesNotContain("segredo-curto", aviso);
        }
        finally
        {
            Environment.SetEnvironmentVariable(Codigo.VariavelDaChave, null);
        }
    }
}
