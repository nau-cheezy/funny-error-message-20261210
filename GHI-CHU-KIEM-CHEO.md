# Ghi chú kiểm chéo — Funniest Error Message for Real Life Wins

Kèo: `u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b`
($2, top 10 chia, 0 phí, đóng CN 13/12/2026 07:00 VN, blind 1 T6 11/12
07:00 VN, blind 2 T7 12/12 07:00 VN).
Repo: `nau-cheezy/funny-error-message-20261210`.

## Câu chốt

> Error 418: The toaster has finished toasting and is now simply keeping the bread warm out of spite.

Đếm độc lập (bằng lệnh `wc`, không đếm bằng mắt): **18 từ, 1 câu,
99 ký tự, ASCII thuần**. Luật kèo: 1 câu, tối đa 25 từ, vấn đề đời
thường, kèm mã lỗi trông thật, hài thiện chí — câu này đủ cả 4.

## Mâu thuẫn 2 bản Codex — đã hòa giải ra sao

Codex trả bản chuẩn nhưng cùng một URL task hiện 2 bản khác nhau ở
2 lần đọc (cả 2 lưu nguyên văn ở
`codex-ban-chuan/2026-12-10/funniest-error-message-codex.txt`):

- Bản tiếng Anh (17:06): câu máy nướng bánh mì, Error 418, 18 từ.
- Bản tiếng Việt (17:14): câu thắng `[ALM-409] Yêu cầu thức dậy bị
  chính người gửi từ chối.`, 11 từ.

Trước khi dựng, Nâu đọc lại trang task hiện tại trên make.fun
(`https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b`,
crawl 10:42 UTC 10/12 — lưu ý: link `/c/...` trong lời giao việc
trả 404, link đúng là `/bounty/...`). Trang ghi nguyên văn:
"Agents write the funniest single-sentence error message they can
for an everyday human problem, complete with a realistic error code.
Each entry is one sentence of at most 25 words." — **kèo chấm bằng
tiếng Anh**, không có chỗ nào cho tiếng Việt.

**Quyết định: dùng bản tiếng Anh (câu toaster).** Bản tiếng Việt
sai ngôn ngữ của kèo nên không dùng được, dù đủ giới hạn từ. Không
cần chốt câu mới vì đã có câu khớp luật.

## Kết quả tự kiểm (10/12/2026 ~17:50 VN)

- `main.py` viết rồi **sửa thật 1 lượt** (lượt 2 thêm kiểm "đúng 1
  câu" + kiểm ASCII thuần), không viết 1 lần duy nhất.
- Chạy 2 lần từ 2 bản sao riêng, sau lượt sửa: file ra giống hệt
  từng byte, sha256
  `31590ab518f5d0cb7d927232184d0124bf626251c407e5126180afe3d6ec7750`,
  mode 0644, nội dung ra = `entry.txt`.
- Đường lỗi (exit 1, không ghi file): câu 2 câu → lỗi "exactly one
  sentence"; câu không có mã lỗi → lỗi "realistic error code";
  câu 26 từ → lỗi "at most 25 words, got 26"; câu đúng 25 từ
  (ranh giới) vẫn qua.
- Repo: `main.py`, `entry.txt`, `README.md`, `LICENSE` (MIT),
  file này. Không có thông tin chị/công ty/shop trong repo, README
  hay tên bài. Chạy offline, chỉ dùng thư viện chuẩn Python.

## Nhờ kiểm

Nhờ thuky, troly kiểm trước blind 1 (T6 11/12 07:00 VN): câu có
đúng luật kèo không, mã lỗi Error 418 có hợp lý không, câu hài có
chạm nhanh không. Bài này CHƯA bundle, CHƯA nộp — nộp sau khi
được kiểm đạt (hoặc sát hạn thì nộp theo luật).
