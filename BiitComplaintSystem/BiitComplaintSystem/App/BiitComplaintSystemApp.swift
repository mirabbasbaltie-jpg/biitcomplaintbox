import SwiftUI
@main struct BiitComplaintSystemApp: App { @StateObject var auth = AuthViewModel(); var body: some Scene { WindowGroup { LoginView().environmentObject(auth) } } }
