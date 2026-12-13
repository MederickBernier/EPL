using System.Data;
using System.Data.Common;
public static class CustomerLookup
{
    public static object? Count(DbConnection db, string name)
    {
        using var command = db.CreateCommand();
        command.CommandText = "SELECT COUNT(*) FROM customers WHERE name = @name";
        var parameter = command.CreateParameter();
        parameter.ParameterName = "@name";
        parameter.DbType = DbType.String;
        parameter.Size = 100;
        parameter.Value = name;
        command.Parameters.Add(parameter);
        return command.ExecuteScalar();
    }
}
