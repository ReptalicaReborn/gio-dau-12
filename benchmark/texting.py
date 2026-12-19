"""T variants use the standard version as their control."""
import re
starts=[
('Đại gia đình ông Bảo','ê m coi giùm t cái sơ đồ nàyy vs, t cx ko bit gọi ai là j nữa 😭\nnhà ông Bảo'),
('Bốn đời nhà cụ Tạo','t vẽ cây gia phả xog lú lun :))\nbốn đời nhà cụ Tạo'),
('Nhà anh Tuấn dùng một cuốn lịch âm giả định','ê cái lịch này nhìnn hơi lạ đúg ko =))\nnhà anh Tuấn xài lịch âm giả định nha'),
('Họ Nguyễn ở quê dùng một cuốn lịch âm giả định','m check dùmm t ngày nào tổ chức đc vs, t tính đi tính lại vẫn rối wa\nhọ Nguyễn ở quê xài lịch âm giả định'),
('Chị Hà giữ tài khoản quỹ giỗ ông nội','ê m ơi nhìn cái sao kê này xogn t hoa mắt luôn 😵‍💫\nchị Hà giữ tk quỹ giỗ ông nội'),
('Trước Tết, bà nội mang theo ví','t đag tính vụ lì xì nè, m tính thử coii\ntrc Tết bà nội đem theo ví'),
('Ngày giỗ, sáu người','ủa r ai vô trc ai 😭 t đọc lạii mấy lần r á\nhôm giỗ có sáu ng'),
('Chiều 30 Tết, bình hoa','ê nghe tụi nhỏ kể xongg t lú ngang :))\nchiều 30 Tết cái bình hoa'),
('Giỗ đầu ông Hòa. Bảy người họ hàng được mời','m coi thử ai đi đc vs, t cx ko bit xếp saoo lun\ngiỗ đầu ông Hòa có bảy ng họ hàng đc mời'),
('Ba anh em góp tiền làm giỗ đầu cho cha','t bấm máy mãii vẫn chx ra, m tính giùm t đc ko\nba anh em góp tiền làm giỗ đầu cho cha'),
('Bé Na','ê vụ xưng hô này gọi sao choo đúg z 😭\nbé Na'),
('Nhóm Zalo chuẩn bị giỗ có bốn người','m đọc thử mấy tin nhắn nàyy ik, t cx ko bit ai nhắn cái j nữa\ngroup zalo lo đám giỗ có bốn ng')]
subs={'bao nhiêu':'bn','bao giờ':'bao h','như thế nào':'ntn','trường hợp':'trg hợp','giao dịch':'gd','chuyển vào':'ck vào','bây giờ':'bh','mọi người':'mn','tin nhắn':'tn','người gửi':'ng gửi','không':'ko','được':'đc','cũng':'cx','biết':'bit','người':'ng','trước':'trc','trong':'trong','những':'nhg','chưa':'chx','với':'vs','vậy':'z','gì':'j','rồi':'r','theo thứ tự':'theo thứ tự','Dữ kiện':'info nè','Câu hỏi':'hỏi xíu nha','Thực tế':'thực tế','Nếu':'nếu','Có':'có','Tổng số':'tổng số'}
pattern=re.compile(r'(?<!\w)(?:'+'|'.join(map(re.escape,subs))+r')(?!\w)')
def chat(k,s):
 old,new=starts[int(k)-1]
 assert s.startswith(old)
 pieces=s[len(old):].split('"')
 for i in range(0,len(pieces),2):
  pieces[i]=pattern.sub(lambda m:subs[m[0]],pieces[i])
 t=new+'"'.join(pieces)
 assert re.findall(r'\d+',s)==re.findall(r'\d+',t)
 assert t.split('"')[1::2]==s.split('"')[1::2]
 return t
