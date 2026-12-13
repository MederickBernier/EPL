import java.io.IOException;
import java.nio.file.*;
final class FileRead {
    byte[] read(Path root, String relativeName) throws IOException {
        return Files.readAllBytes(root.resolve(relativeName));
    }
}
