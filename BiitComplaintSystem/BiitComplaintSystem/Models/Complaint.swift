import Foundation
struct Complaint: Codable, Identifiable { let complaint_id:Int; let location:String; let description:String; let effectiveness:String; let status:String; let submitted_dt:String; var id:Int{complaint_id} }
