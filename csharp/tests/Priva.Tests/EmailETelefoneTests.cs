namespace Priva.Tests;

public class EmailETelefoneTests
{
    public static TheoryData<string, string, string> Emails => Casos.EntradaEsperado("email", "ocultar");
    public static TheoryData<string, string, string> Telefones => Casos.EntradaEsperado("telefone", "ocultar");

    [Theory, MemberData(nameof(Emails))]
    public void OcultarEmail(string descricao, string entrada, string esperado)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Priva.Emails.Ocultar(entrada));
    }

    [Theory, MemberData(nameof(Telefones))]
    public void OcultarTelefone(string descricao, string entrada, string esperado)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Telefone.Ocultar(entrada));
    }
}
