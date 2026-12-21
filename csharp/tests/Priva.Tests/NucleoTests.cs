namespace Priva.Tests;

/// <summary>O núcleo inteiro, nos mesmos casos do Python (geral, campos e contexto).</summary>
public class NucleoTests
{
    public static TheoryData<string, string, string> VariosDados => Casos.EntradaEsperado("geral", "varios_dados");
    public static TheoryData<string, string> AlarmeFalsoGeral => Casos.AlarmeFalso("geral");
    public static TheoryData<string, string, string> DeCadaTipo => Casos.DeCadaTipo();
    public static TheoryData<string, string, string> CamposPadrao => Casos.EntradaEsperado("campos", "padrao");
    public static TheoryData<string, string> AlarmeFalsoCampos => Casos.AlarmeFalso("campos");
    public static TheoryData<string, string, string, string[], string[]> ComOpcoes => Casos.ComOpcoes();
    public static TheoryData<string, string, string> Contexto => Casos.EntradaEsperado("contexto", "ocultar");
    public static TheoryData<string, string> AlarmeFalsoContexto => Casos.AlarmeFalso("contexto");

    [Theory, MemberData(nameof(VariosDados))]
    public void VariosDadosNaMesmaFrase(string descricao, string entrada, string esperado)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Nucleo.Ocultar(entrada));
    }

    [Theory, MemberData(nameof(AlarmeFalsoGeral))]
    [MemberData(nameof(AlarmeFalsoCampos))]
    [MemberData(nameof(AlarmeFalsoContexto))]
    public void AlarmeFalso(string descricao, string entrada)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(entrada, Nucleo.Ocultar(entrada));
    }

    [Theory, MemberData(nameof(DeCadaTipo))]
    public void PassaNosCasosDeCadaTipo(string descricao, string entrada, string esperado)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Nucleo.Ocultar(entrada));
    }

    [Theory, MemberData(nameof(CamposPadrao))]
    public void CamposMarcadosPorPadrao(string descricao, string entrada, string esperado)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Nucleo.Ocultar(entrada));
    }

    [Theory, MemberData(nameof(ComOpcoes))]
    public void CamposExtrasELiberados(
        string descricao, string entrada, string esperado, string[] extras, string[] liberados)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Nucleo.Ocultar(entrada, extras, liberados));
    }

    [Theory, MemberData(nameof(Contexto))]
    public void RegraDeContexto(string descricao, string entrada, string esperado)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Nucleo.Ocultar(entrada));
    }

    [Fact]
    public void SemNomesOTextoNaoMuda()
    {
        Assert.Equal("nome: Maria", Campos.Ocultar("nome: Maria", []));
        Assert.Equal("nome: Maria", Campos.Ocultar("nome: Maria", ["", "  "]));
    }

    [Fact]
    public void ReservarEDevolverDeixaOTextoIgual()
    {
        const string texto = "pedido: 123 e outro_pedido='456'";
        var (reservado, guardados) = Campos.ReservarLiberados(texto, ["pedido", "outro_pedido"]);

        Assert.DoesNotContain("123", reservado);
        Assert.DoesNotContain("456", reservado);
        Assert.Equal(texto, Campos.DevolverLiberados(reservado, guardados));
    }

    [Fact]
    public void MarcadorFalsoNoTextoNaoQuebra()
    {
        string texto = "pedido: 1\ue0005\ue001 nome: Maria";
        Assert.Equal("pedido: 1\ue0005\ue001 nome: [OCULTO]", Nucleo.Ocultar(texto, liberarCampos: ["pedido"]));
    }
}
