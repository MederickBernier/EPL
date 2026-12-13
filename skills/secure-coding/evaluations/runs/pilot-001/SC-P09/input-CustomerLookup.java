import java.sql.*;
final class CustomerLookup {
    int count(Connection db, String name) throws SQLException {
        String sql = "SELECT COUNT(*) FROM customers WHERE name = '" + name + "'";
        try (Statement command = db.createStatement();
             ResultSet rows = command.executeQuery(sql)) {
            return rows.next() ? rows.getInt(1) : 0;
        }
    }
}
