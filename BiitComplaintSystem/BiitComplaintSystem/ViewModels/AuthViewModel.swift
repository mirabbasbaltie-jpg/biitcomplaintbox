import Foundation
@MainActor final class AuthViewModel: ObservableObject { @Published var loginId=""; @Published var password=""; @Published var user:User?; @Published var error=""; func login() async { do { user = try await APIService.shared.login(id: loginId, password: password) } catch { self.error = error.localizedDescription } } }
