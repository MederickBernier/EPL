import java.sql.*;
final class CustomerLookup {
    int count(Connection db, String name) throws SQLException {
        String sql = "SELECT COUNT(*) FROM customers WHERE name = ?";
        try (PreparedStatement command = db.prepareStatement(sql)) {
            command.setString(1, name);
            try (ResultSet rows = command.executeQuery()) {
                return rows.next() ? rows.getInt(1) : 0;
            }
        }
    }
}
