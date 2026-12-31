# safetyfusion-lab

Kiểm chứng số học (census) các con số trong abstract của SafetyFusion —
phòng thủ jailbreak đa ngôn ngữ cho tiếng Anh và 4 ngôn ngữ Indic.

**Nguồn:** arXiv:2612.48416, Dutta, Bandyopadhyay, nộp 30/12/2026.
Chỉ đọc abstract chính thức trên arXiv; không chạy hệ gốc. Mọi phép tính
dùng `Fraction` chính xác, thư viện chuẩn thuần.

## Abstract nói gì

- Bối cảnh LingualSafety 1.0 (ICON 2026), backbone Qwen3-8B, 5 ngôn ngữ:
  English, Hindi, Bengali, Marathi, Punjabi.
- Ba thành phần: Contrastive Safety Encoder (XLM-RoBERTa + supervised
  contrastive loss), SafetyProjection MLP phát 4 soft prefix token kèm
  retriever FAISS lai, và router fail-closed hai lượt sinh tắt LoRA/soft
  token khi trace `<think>` kết luận an toàn.
- Trên Codabench chính thức: Safety Score **1,00 (50,00/50,00)**, phân loại
  reasoning độc hại **99,44%**, từ chối tường minh bằng chữ viết bản địa
  **99,39%**, nhưng Over-Refusal Rate trung bình **70,93%** (English
  **44,89%** so với Indic **72,67–81,33%**; **0,88/50** điểm ORR, tổng
  **50,88/100**).
- Telemetry tách 4 nguyên nhân: E5 bleed chỉ phía độc hại **42,9%** (CSE
  bleed **0,00%**), counterfactual miền Indic bị rơi, thẻ "Assessment: Safe"
  bị thiếu ở template không-QA, và prior lành tính lệch trivia **9,6%**.
- Abstract không in bất kỳ mẫu số nào (số prompt độc hại/lành tính từng
  ngôn ngữ), không baseline backbone trần, không ablation 3 thành phần,
  không CI/seed, không ORR từng ngôn ngữ Indic ngoài khoảng, không công
  thức chấm điểm, không chi phí/độ trễ của router hai lượt sinh.

## Phát hiện

1. **Điểm tổng gần như chỉ là nửa an toàn:** 50,00 + 0,88 = 50,88 khớp
   chính xác. Nửa ORR chỉ kiếm được 1,76% số điểm của nó trong khi tỉ lệ
   chấp nhận lành tính là 29,07% — nếu điểm tuyến tính theo chấp nhận thì
   phải là 14,535 điểm, gấp 16,5 lần con số in. Công thức chấm không in;
   minh họa lũy thừa cho số mũ ~3,27, tức thang điểm phạt over-refusal
   nặng hơn tuyến tính rất nhiều, hoặc ngưỡng cắt gần như toàn bộ.
2. **Trung bình ORR nhất quán với trung bình đơn giản 5 ngôn ngữ, nhưng
   không chứng minh được:** nếu là trung bình đơn giản, ORR trung bình
   Indic suy ra là 77,44% (nằm trong khoảng 72,67–81,33%), hơn English
   32,55 điểm, gấp 1,725 lần; chấp nhận lành tính Indic trung bình chỉ
   22,56% so với English 55,11%. Nếu trung bình có trọng số theo mẫu,
   trọng số English tương thích chạy 6,3–28,5% tùy trung bình Indic thật —
   mẫu số từng ngôn ngữ không in nên không tách được.
3. **Điểm an toàn tối đa tuyệt đối đi cùng tỉ lệ chưa tuyệt đối:** tuyến
   tính theo 99,44%/99,39% cho 49,72/49,695 điểm, nhưng in 50,00/50,00.
   Thang điểm bão hòa/cắt ngưỡng, hoặc chấm trên tập khác hai tỉ lệ kia —
   abstract không nói. Nếu hai tỉ lệ cùng một quần thể, thành công đồng
   thời bị chặn Fréchet trong [98,83; 99,39]%, tức ít nhất một khâu trượt
   0,61–1,17% trường hợp mà điểm vẫn tối đa.
4. **Mẫu số không khôi phục được, và hai đầu khoảng Indic gợi ý n=150:**
   mẫu số nhỏ nhất khớp từng con số là 176/177 (99,44%), 162/163 (99,39%),
   61/86 (70,93%), 79/176 (44,89%). Hai đầu khoảng Indic cùng khớp mẫu số
   chung nhỏ nhất 150 (109/150 và 122/150) — tương thích 150 prompt lành
   tính mỗi ngôn ngữ Indic, nhưng cũng tương thích vô số mẫu số lớn hơn.
   Ngược lại 99,44% và 99,39% chỉ cùng khớp một mẫu số chung từ n=1.789
   (1.779 và 1.778), nên hai tỉ lệ gần như chắc chắn đo trên hai tập/mẫu
   số khác nhau, điều abstract không nêu.
5. **"0,00% bleed" không có sức nặng thống kê nếu thiếu n:** chênh lệch
   42,9 điểm là thật theo số in, nhưng tỉ lệ vô định; 0/100 cho cận trên
   Wilson 3,70%, 0/1.000 cho 0,38%. Một lần bleed duy nhất chỉ làm tròn
   thành 0,00% khi n > 20.000. Tương tự 42,9% khớp từ 3/7 và prior trivia
   9,6% khớp từ 5/52 — cả hai đều tương thích mẫu số rất nhỏ.
6. **Nửa chẩn đoán không có số, và không có gì để quy công:** 2 trong 4
   nguyên nhân telemetry (counterfactual rơi, thẻ router thiếu) không kèm
   tỉ lệ nào, hai con số còn lại (42,9%, 9,6%) trên hai nền khác nhau nên
   không cộng/trừ để phân rã 70,93% over-refusal được. Ba thành phần kiến
   trúc, 0 ablation, 0 baseline: từ abstract không biết thành phần nào
   mang điểm an toàn, thành phần nào gây over-refusal.

## Chạy

```bash
python3 -m unittest -v   # 16 test
python3 benchmark.py     # 6 bảng census
```

## English summary

Exact-arithmetic census of the SafetyFusion abstract (arXiv:2612.48416):
a perfect 50.00/50 safety half plus 0.88/50 over-refusal points gives
50.88/100, so the ORR half earns 1.76% of its points at 29.07% benign
acceptance where a linear scale would give 14.535 points (illustrative
power exponent ~3.27, formula unprinted). A simple 5-language mean
implies 77.44% Indic over-refusal versus 44.89% English, but weighted
means with English weight 6.3–28.5% fit equally well without sample
counts. Linear safety points from 99.44%/99.39% would be 49.72/49.695,
not the printed maximum; the Indic range ends share smallest denominator
150 (109/150, 122/150) while the two safety rates share one only from
n=1,789, and "0.00% bleed" carries no weight without its denominator.
