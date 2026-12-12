import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;
import javax.sql.DataSource;

/** Metadata and body are committed together, as in the JSP board lab. */
public final class BoardWriteTransaction {
    private final DataSource dataSource;

    public BoardWriteTransaction(DataSource dataSource) {
        this.dataSource = dataSource;
    }

    public int write(String writerId, String writerName, String title, String content)
            throws SQLException {
        try (Connection conn = dataSource.getConnection()) {
            conn.setAutoCommit(false);
            try {
                int articleNo = insertArticle(conn, writerId, writerName, title);
                try (PreparedStatement statement = conn.prepareStatement(
                        "INSERT INTO article_content (article_no, content) VALUES (?, ?)")) {
                    statement.setInt(1, articleNo);
                    statement.setString(2, content);
                    statement.executeUpdate();
                }
                conn.commit();
                return articleNo;
            } catch (SQLException | RuntimeException failure) {
                try {
                    conn.rollback();
                } catch (SQLException rollbackFailure) {
                    failure.addSuppressed(rollbackFailure);
                }
                throw failure;
            }
        }
    }

    private static int insertArticle(
            Connection conn, String writerId, String writerName, String title)
            throws SQLException {
        String sql = "INSERT INTO article "
                + "(writer_id, writer_name, title, regdate, moddate) "
                + "VALUES (?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)";
        try (PreparedStatement statement =
                     conn.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {
            statement.setString(1, writerId);
            statement.setString(2, writerName);
            statement.setString(3, title);
            if (statement.executeUpdate() != 1) {
                throw new SQLException("Exactly one article row must be created.");
            }
            try (ResultSet keys = statement.getGeneratedKeys()) {
                if (!keys.next()) {
                    throw new SQLException("Article number was not generated.");
                }
                return keys.getInt(1);
            }
        }
    }
}
