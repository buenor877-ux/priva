namespace Priva.Tests;

public class CnpjTests
{
    public static TheoryData<string, string, bool> Digitos => Casos.Digito("cnpj", "caracteres");
    public static TheoryData<string, string, string> Ocultar => Casos.EntradaEsperado("cnpj", "ocultar");

    [Theory, MemberData(nameof(Digitos))]
    public void DigitoVerificador(string descricao, string caracteres, bool valido)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(valido, Cnpj.Valido(caracteres));
    }

    [Theory, MemberData(nameof(Ocultar))]
    public void OcultarCnpj(string descricao, string entrada, string esperado)
    {
        Assert.NotEmpty(descricao);
        Assert.Equal(esperado, Cnpj.Ocultar(entrada));
    }
}
