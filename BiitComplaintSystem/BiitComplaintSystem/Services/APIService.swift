import Foundation
final class APIService {
 static let shared = APIService(); private let base = NetworkManager.shared.baseURL
 func login(id:String,password:String) async throws -> User { var r=URLRequest(url: base.appendingPathComponent("auth/login")); r.httpMethod="POST"; r.setValue("application/json", forHTTPHeaderField: "Content-Type"); r.httpBody=try JSONEncoder().encode(["login_id":id,"password":password]); let(d,_)=try await URLSession.shared.data(for:r); return try JSONDecoder().decode(User.self, from:d)}
}
