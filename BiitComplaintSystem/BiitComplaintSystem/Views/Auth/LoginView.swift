import SwiftUI
struct LoginView: View { @EnvironmentObject var auth:AuthViewModel
 var body: some View { NavigationStack { VStack(spacing:12){ Text("BiitComplaintSystem").font(.title2).bold(); TextField("Login ID", text:$auth.loginId).textFieldStyle(.roundedBorder); SecureField("Password", text:$auth.password).textFieldStyle(.roundedBorder); Button("Login"){ Task{ await auth.login() } }.buttonStyle(.borderedProminent); if !auth.error.isEmpty { Text(auth.error).foregroundStyle(.red)}; if let u=auth.user { Text("Logged in: \(u.full_name) [\(u.role)]") } }.padding() } }
}
#Preview { LoginView().environmentObject(AuthViewModel()) }
