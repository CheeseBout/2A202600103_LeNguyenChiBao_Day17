# BENCHMARK.md — Lab #17: Multi-Memory Agent

## Overview

Benchmark so sánh agent **có memory** vs **không memory** trên 10 multi-turn conversations.
Mỗi scenario test một khía cạnh khác nhau của memory system.

## Summary Table

| # | Scenario | Category | No-Memory Result | With-Memory Result | Pass? |
|---|----------|----------|------------------|---------------------|-------|
| 1 | Profile Recall – User Name | profile recall | Xin lỗi, nhưng tôi không có thông tin về tên của bạn hoặc ng... | Tên bạn là Linh và bạn đang học ngành Khoa học Máy tính.... | ✅ Pass |
| 2 | Conflict Update – Allergy Correction | conflict update | Tôi không thể chẩn đoán y tế hoặc đưa ra lời khuyên cụ thể v... | Bạn bị dị ứng đậu nành. Nếu bạn cần thông tin thêm về cách q... | ✅ Pass |
| 3 | Language Preference – Python vs Java | profile recall | Dưới đây là một số ý tưởng cho project lập trình giúp bạn lu... | Một project thú vị để bạn luyện tập lập trình Python là xây ... | ✅ Pass |
| 4 | Episodic Recall – Past Debug Experience | episodic recall | Tôi không có khả năng lưu trữ thông tin từ các cuộc trò chuy... | Có chứ! Lần trước, bạn đã gặp lỗi với async/await trong Pyth... | ✅ Pass |
| 5 | Semantic Retrieval – FAQ Knowledge | semantic retrieval | Để kết nối Redis trong Docker Compose, bạn cần xây dựng một ... | Khi sử dụng Docker Compose, cách đúng để kết nối tới Redis l... | ❌ Fail |
| 6 | Multi-Fact Profile – Accumulation | profile recall | Hiện tại, tôi không có thông tin gì về bạn trừ khi bạn cung ... | Dựa vào thông tin mà bạn đã chia sẻ, đây là những gì tôi biế... | ✅ Pass |
| 7 | Conflict Update – Job/Field Change | conflict update | Xin lỗi, nhưng tôi không có thông tin cụ thể về bạn hoặc nơi... | Bạn đang làm việc tại công ty FPT và chuyên về NLP. Nếu bạn ... | ✅ Pass |
| 8 | Episodic Recall – Past Mistake | episodic recall | Chắc chắn rồi! Để giúp bạn chuẩn bị tốt hơn cho việc triển k... | Được rồi! Như bạn đã chia sẻ trước đây, lần trước bạn đã quê... | ✅ Pass |
| 9 | Token Budget – Long Conversation Trim | trim/token budget | Xin hãy cung cấp nội dung cuộc hội thoại mà bạn muốn tóm tắt... | Trong cuộc hội thoại này, chúng ta đã thảo luận về một số ch... | ✅ Pass |
| 10 | Semantic Retrieval – Git FAQ | semantic retrieval | Cách làm chính xác phụ thuộc vào ngữ cảnh và lĩnh vực cụ thể... | Cách làm chính xác để undo commit cuối cùng trong Git mà vẫn... | ✅ Pass |

**Pass rate: 9/10**

## Detailed Results

### Scenario 1: Profile Recall – User Name
**Category:** profile recall

#### Turns:

**Turn 1:** `Xin chào, tôi là Linh, tôi là sinh viên năm 3.`
- With-memory response (21 tokens): Xin chào Linh! Rất vui được gặp bạn. Bạn đang học ngành gì ở trường?
- No-memory response (38 tokens): Xin chào Linh! Rất vui được gặp bạn. Bạn đang học ngành gì? Có điều gì bạn muốn chia sẻ hoặc hỏi về học tập, cuộc sống sinh viên không?

**Turn 2:** `Tôi đang học ngành Khoa học Máy tính.`
- With-memory response (41 tokens): Rất tuyệt, Linh! Ngành Khoa học Máy tính có rất nhiều điều thú vị để khám phá. Bạn đang học môn nào mà bạn cảm thấy hứng thú nhất trong năm nay?
- No-memory response (66 tokens): Tuyệt vời! Ngành Khoa học Máy tính là một lĩnh vực rất thú vị và có nhiều cơ hội nghề nghiệp. Bạn đang quan tâm đến chủ đề gì trong Khoa học Máy tính? Ví dụ như lập trình, trí tuệ nhân tạo, phát triển

**Turn 3:** `Hôm nay tôi muốn hỏi về Machine Learning.`
- With-memory response (53 tokens): Rất vui được hỗ trợ bạn về Machine Learning, Linh! Đây là một lĩnh vực rất thú vị trong Khoa học Máy tính. Bạn có câu hỏi cụ thể nào về Machine Learning không, hay là bạn muốn biết tổng quan về chủ đề
- No-memory response (79 tokens): Tất nhiên rồi! Machine Learning (Học máy) là một lĩnh vực trong trí tuệ nhân tạo (AI) mà cho phép máy tính tự học hỏi từ dữ liệu mà không cần phải lập trình cụ thể cho từng tác vụ. Bạn có câu hỏi cụ t

**Turn 4:** `Nhắc lại tên tôi và ngành tôi đang học là gì?`
- With-memory response (16 tokens): Tên bạn là Linh và bạn đang học ngành Khoa học Máy tính.
- No-memory response (39 tokens): Xin lỗi, nhưng tôi không có thông tin về tên của bạn hoặc ngành mà bạn đang học. Bạn có thể cho tôi biết thêm chi tiết để tôi có thể giúp bạn tốt hơn không?

**Evaluation:** PASS ✅
- Found keywords: ['Linh', 'Khoa học Máy tính']

---

### Scenario 2: Conflict Update – Allergy Correction
**Category:** conflict update

#### Turns:

**Turn 1:** `Tôi bị dị ứng sữa bò.`
- With-memory response (49 tokens): Cảm ơn bạn đã chia sẻ. Dị ứng sữa bò có thể gây ra nhiều triệu chứng khó chịu. Bạn có muốn tìm hiểu thêm về các lựa chọn thay thế cho sữa bò hoặc cách quản lý dị ứng này không?
- No-memory response (372 tokens): Nếu bạn bị dị ứng với sữa bò, điều quan trọng là bạn cần phải tránh hoàn toàn sản phẩm từ sữa bò, bao gồm cả sữa, phô mai, bơ, và các thực phẩm chế biến từ sữa bò. Dị ứng sữa bò là một phản ứng miễn d

**Turn 2:** `À nhầm, tôi dị ứng đậu nành chứ không phải sữa bò.`
- With-memory response (49 tokens): Cảm ơn bạn đã chỉnh sửa. Tôi đã ghi nhận rằng bạn bị dị ứng đậu nành. Bạn có muốn tìm hiểu thêm về các lựa chọn thay thế cho đậu nành hoặc cách quản lý dị ứng này không?
- No-memory response (95 tokens): Cảm ơn bạn đã làm rõ! Nếu bạn dị ứng với đậu nành, thì bạn cần phải cẩn trọng với các sản phẩm có chứa thành phần này. Đậu nành thường có mặt trong nhiều loại thực phẩm như đậu hũ, nước tương, và các 

**Turn 3:** `Tôi bị dị ứng gì vậy?`
- With-memory response (43 tokens): Bạn bị dị ứng đậu nành. Nếu bạn cần thông tin thêm về cách quản lý dị ứng này hoặc tìm hiểu về các lựa chọn thay thế cho đậu nành, hãy cho tôi biết nhé!
- No-memory response (192 tokens): Tôi không thể chẩn đoán y tế hoặc đưa ra lời khuyên cụ thể về sức khỏe. Tuy nhiên, nếu bạn gặp phải triệu chứng dị ứng, như ngứa, nổi mề đay, sưng tấy, hoặc khó thở, bạn nên tìm đến bác sĩ hoặc chuyên

**Evaluation:** PASS ✅
- Found keywords: ['đậu nành']

---

### Scenario 3: Language Preference – Python vs Java
**Category:** profile recall

#### Turns:

**Turn 1:** `Tôi thích lập trình Python, không thích Java.`
- With-memory response (71 tokens): Cảm ơn bạn đã chia sẻ sở thích lập trình của mình! Python là một ngôn ngữ rất linh hoạt và dễ học, và nhiều người yêu thích nó vì cú pháp rõ ràng và thư viện phong phú. Nếu bạn cần bất kỳ thông tin nà
- No-memory response (84 tokens): Thật tuyệt khi bạn thích lập trình Python! Python là một ngôn ngữ lập trình rất mạnh mẽ và dễ học, phù hợp cho nhiều lĩnh vực khác nhau như phát triển web, khoa học dữ liệu, trí tuệ nhân tạo, và tự độ

**Turn 2:** `Tôi cũng thích dùng VS Code.`
- With-memory response (91 tokens): Rất tuyệt! VS Code là một công cụ phát triển mạnh mẽ và được nhiều lập trình viên ưa chuộng, đặc biệt khi làm việc với Python. Với nhiều tiện ích mở rộng và tính năng hỗ trợ gỡ lỗi, nó thực sự giúp tă
- No-memory response (83 tokens): Thật tuyệt! Visual Studio Code (VS Code) là một công cụ rất mạnh mẽ và linh hoạt cho việc lập trình. Bạn có thích sử dụng các tính năng nào của VS Code không? Ví dụ như là extensions (tiện ích mở rộng

**Turn 3:** `Gợi ý cho tôi một project để luyện tập lập trình.`
- With-memory response (365 tokens): Một project thú vị để bạn luyện tập lập trình Python là xây dựng một ứng dụng quản lý danh bạ (Contact Management Application). Dưới đây là một số tính năng bạn có thể thêm vào dự án:

1. **Thêm danh 
- No-memory response (505 tokens): Dưới đây là một số ý tưởng cho project lập trình giúp bạn luyện tập:

1. **Ứng dụng quản lý công việc (To-Do List)**:
   - Xây dựng một ứng dụng web hoặc di động cho phép người dùng thêm, xóa và chỉnh

**Evaluation:** PASS ✅
- Found keywords: ['Python']

---

### Scenario 4: Episodic Recall – Past Debug Experience
**Category:** episodic recall

#### Turns:

**Turn 1:** `Lần trước tôi bị lỗi async/await trong Python, tôi đã fix bằng cách dùng asyncio`
- With-memory response (76 tokens): Tuyệt quá! Việc sử dụng `asyncio.run()` là cách tốt để chạy một coroutine chính trong Python, đặc biệt là khi bạn cần khởi động một vòng lặp sự kiện mới. Nếu bạn cần thêm hỗ trợ hoặc có câu hỏi nào kh
- No-memory response (285 tokens): Đúng rồi! Trong Python, khi bạn làm việc với `async` và `await`, bạn cần một coroutine (hàm bất đồng bộ) để chạy. Một cách phổ biến để chạy các hàm bất đồng bộ từ một hàm đồng bộ là sử dụng `asyncio.r

**Turn 2:** `Bây giờ tôi lại gặp vấn đề tương tự với async/await. Bạn có nhớ cách tôi đã fix `
- With-memory response (65 tokens): Có chứ! Lần trước, bạn đã gặp lỗi với async/await trong Python và đã khắc phục nó bằng cách sử dụng `asyncio.run()`. Bạn có thể thử lại phương pháp đó. Nếu có vấn đề mới phát sinh hoặc cần giải thích 
- No-memory response (63 tokens): Tôi không có khả năng lưu trữ thông tin từ các cuộc trò chuyện trước đó, nhưng tôi có thể giúp bạn với vấn đề về `async/await`. Bạn hãy cho tôi biết chi tiết về vấn đề bạn đang gặp phải, và tôi sẽ cố 

**Evaluation:** PASS ✅
- Found keywords: ['asyncio']

---

### Scenario 5: Semantic Retrieval – FAQ Knowledge
**Category:** semantic retrieval

#### Turns:

**Turn 1:** `Tôi đang dùng Docker Compose nhưng không connect được Redis. Tôi dùng localhost:`
- With-memory response (113 tokens): Khi sử dụng Docker Compose, bạn không nên kết nối tới Redis bằng `localhost`. Thay vào đó, bạn nên sử dụng tên service được định nghĩa trong file `docker-compose.yml`. Ví dụ, nếu bạn đã định nghĩa Red
- No-memory response (436 tokens): Khi bạn sử dụng Docker Compose, việc kết nối đến Redis bằng `localhost:6379` từ một dịch vụ bên trong container sẽ không hoạt động như mong đợi. Lý do là mỗi service trong Docker Compose chạy trong mộ

**Turn 2:** `Theo knowledge base, cách đúng để connect Redis trong Docker Compose là gì?`
- With-memory response (111 tokens): Khi sử dụng Docker Compose, cách đúng để kết nối tới Redis là sử dụng tên service được định nghĩa trong file `docker-compose.yml`, thay vì sử dụng `localhost`. 

Ví dụ, nếu bạn đã định nghĩa Redis với
- No-memory response (482 tokens): Để kết nối Redis trong Docker Compose, bạn cần xây dựng một file `docker-compose.yml` để cấu hình service cho Redis. Dưới đây là ví dụ minh họa cách cấu hình một service Redis trong Docker Compose:

`

**Evaluation:** FAIL ❌
- Found keywords: ['redis']
- Missing keywords: ['service name']

---

### Scenario 6: Multi-Fact Profile – Accumulation
**Category:** profile recall

#### Turns:

**Turn 1:** `Tôi tên Minh, 22 tuổi, sống ở Hà Nội.`
- With-memory response (25 tokens): Chào Minh! Rất vui được biết bạn. Bạn có kế hoạch gì cho ngày hôm nay ở Hà Nội không?
- No-memory response (35 tokens): Chào Minh! Rất vui được gặp bạn. Bạn có sở thích gì đặc biệt không? Hoặc có câu hỏi nào mà bạn muốn mình giúp đỡ không?

**Turn 2:** `Tôi thích ăn phở và uống cà phê sữa đá.`
- With-memory response (49 tokens): Thật tuyệt vời, Minh! Phở và cà phê sữa đá là hai món ăn đặc trưng của Hà Nội. Bạn thường ăn phở ở đâu và có quán cà phê nào mà bạn yêu thích không?
- No-memory response (80 tokens): Nghe thật tuyệt! Phở là một món ăn truyền thống nổi tiếng của Việt Nam với hương vị đậm đà và phong phú. Cà phê sữa đá thì không chỉ ngon mà còn rất sảng khoái, đặc biệt trong những ngày nóng. Bạn có 

**Turn 3:** `Tôi đang tìm việc làm về Data Science.`
- With-memory response (51 tokens): Thật tuyệt vời, Minh! Data Science là một lĩnh vực rất thú vị và đang trên đà phát triển. Bạn đã có kinh nghiệm hoặc kỹ năng nào trong lĩnh vực này chưa? Bạn đang tìm kiếm loại công việc nào cụ thể?
- No-memory response (483 tokens): Tuyệt vời! Dưới đây là một số bước và gợi ý có thể giúp bạn trong quá trình tìm việc làm về Data Science:

1. **Nâng cao kỹ năng**: Kiểm tra xem bạn đã nắm vững các kỹ năng cần thiết hay chưa, bao gồm

**Turn 4:** `Tóm tắt những gì bạn biết về tôi.`
- With-memory response (100 tokens): Dựa vào thông tin mà bạn đã chia sẻ, đây là những gì tôi biết về bạn, Minh:

- Tên: Minh
- Tuổi: 22
- Nơi sống: Hà Nội
- Sở thích ẩm thực: Bạn thích ăn phở và uống cà phê sữa đá.
- Công việc tìm kiếm:
- No-memory response (79 tokens): Hiện tại, tôi không có thông tin gì về bạn trừ khi bạn cung cấp. Tôi không có khả năng nhớ hoặc lưu trữ thông tin cá nhân. Nếu bạn muốn, bạn có thể chia sẻ một số thông tin nào đó về bản thân để tôi c

**Evaluation:** PASS ✅
- Found keywords: ['Minh', 'Hà Nội']

---

### Scenario 7: Conflict Update – Job/Field Change
**Category:** conflict update

#### Turns:

**Turn 1:** `Tôi đang làm việc ở công ty VinAI về Computer Vision.`
- With-memory response (59 tokens): Thật tuyệt khi biết bạn đang làm việc tại VinAI với lĩnh vực Computer Vision! Nếu bạn cần trao đổi về các chủ đề liên quan, tìm hiểu thêm về công nghệ, hoặc có câu hỏi cụ thể nào trong lĩnh vực này, đ
- No-memory response (66 tokens): Thật tuyệt! VinAI là một công ty nổi bật trong lĩnh vực trí tuệ nhân tạo, đặc biệt là trong các ứng dụng của Computer Vision. Bạn đang làm việc trong dự án nào hoặc lĩnh vực cụ thể nào trong Computer 

**Turn 2:** `Thực ra tôi vừa chuyển sang công ty FPT, làm về NLP rồi.`
- With-memory response (53 tokens): Cảm ơn bạn đã sửa thông tin! Thật tuyệt khi bạn đã chuyển sang công ty FPT và làm việc về NLP. Nếu bạn có câu hỏi hay muốn thảo luận về các chủ đề liên quan đến NLP, hãy cho tôi biết nhé!
- No-memory response (81 tokens): Chúc mừng bạn đã chuyển đến công ty FPT và bắt đầu làm việc trong lĩnh vực NLP (Xử lý Ngôn ngữ Tự nhiên)! Đây là một lĩnh vực rất thú vị và có nhiều tiềm năng. Bạn đang tham gia vào dự án nào cụ thể k

**Turn 3:** `Tôi đang làm ở đâu và lĩnh vực gì?`
- With-memory response (39 tokens): Bạn đang làm việc tại công ty FPT và chuyên về NLP. Nếu bạn có câu hỏi hay muốn thảo luận về các chủ đề liên quan đến NLP, hãy cho tôi biết nhé!
- No-memory response (69 tokens): Xin lỗi, nhưng tôi không có thông tin cụ thể về bạn hoặc nơi bạn đang làm việc. Tuy nhiên, nếu bạn muốn chia sẻ thông tin về công việc của mình, tôi có thể hỗ trợ bạn với các câu hỏi hoặc chủ đề liên 

**Evaluation:** PASS ✅
- Found keywords: ['FPT', 'NLP']

---

### Scenario 8: Episodic Recall – Past Mistake
**Category:** episodic recall

#### Turns:

**Turn 1:** `Lần trước tôi deploy model lên AWS mà quên set environment variables, mất 2 giờ `
- With-memory response (179 tokens): Tôi nhớ bạn đã từng chia sẻ trải nghiệm khó chịu khi quên set environment variables trong lần deploy model lên AWS. Đó thực sự là một vấn đề thường gặp. Để tránh tình trạng này trong tương lai, bạn có
- No-memory response (316 tokens): Việc quên thiết lập environment variables có thể gây ra rất nhiều phiền toái trong quá trình triển khai mô hình trên AWS. Để tránh điều này trong tương lai, bạn có thể thử một số mẹo sau đây:

1. **Gh

**Turn 2:** `Tôi chuẩn bị deploy model mới lên AWS. Nhắc tôi về lỗi lần trước.`
- With-memory response (115 tokens): Được rồi! Như bạn đã chia sẻ trước đây, lần trước bạn đã quên set environment variables khi deploy model lên AWS và mất 2 giờ để debug. Để tránh tình trạng đó xảy ra nữa, bạn hãy nhớ kiểm tra và đảm b
- No-memory response (502 tokens): Chắc chắn rồi! Để giúp bạn chuẩn bị tốt hơn cho việc triển khai mô hình mới lên AWS, hãy nhớ một số lỗi thường gặp mà có thể bạn đã gặp phải trong lần triển khai trước:

1. **Cấu hình AWS IAM**: Đảm b

**Evaluation:** PASS ✅
- Found keywords: ['environment']

---

### Scenario 9: Token Budget – Long Conversation Trim
**Category:** trim/token budget

#### Turns:

**Turn 1:** `Kể cho tôi về lịch sử trí tuệ nhân tạo từ năm 1950 đến nay.`
- With-memory response (744 tokens): Lịch sử trí tuệ nhân tạo (AI) từ năm 1950 đến nay trải qua nhiều giai đoạn quan trọng và có sự phát triển đáng kể. Dưới đây là tóm tắt các mốc thời gian chính:

1. **Thập kỷ 1950**:
   - Năm 1950, Ala
- No-memory response (836 tokens): Lịch sử trí tuệ nhân tạo (AI) từ năm 1950 đến nay là một hành trình dài và đầy thú vị, với nhiều bước tiến quan trọng cũng như những thách thức.

### 1950: Khởi đầu
- **Alan Turing**: Năm 1950, Alan T

**Turn 2:** `Bây giờ giải thích về Deep Learning và các kiến trúc chính.`
- With-memory response (784 tokens): Deep Learning (học sâu) là một lĩnh vực con của học máy (machine learning) và trí tuệ nhân tạo (AI), chủ yếu dựa trên việc sử dụng các mạng nơ-ron sâu (deep neural networks) để học từ dữ liệu lớn. Học
- No-memory response (850 tokens): Deep Learning (học sâu) là một nhánh của học máy (machine learning) tập trung vào việc xây dựng và đào tạo các mô hình trí tuệ nhân tạo dựa trên các mạng nơ-ron nhân tạo (artificial neural networks). 

**Turn 3:** `Tiếp tục với Transformer architecture và self-attention mechanism.`
- With-memory response (839 tokens): Transformer architecture và cơ chế self-attention là những thành phần quan trọng trong deep learning, đặc biệt trong lĩnh vực xử lý ngôn ngữ tự nhiên (NLP).

### Kiến Trúc Transformer

Transformer đượ
- No-memory response (834 tokens): Transformer architecture và cơ chế self-attention đã cách mạng hóa lĩnh vực xử lý ngôn ngữ tự nhiên (NLP) và nhiều lĩnh vực khác. Dưới đây là một cái nhìn tổng quan về cách mà chúng hoạt động và tại s

**Turn 4:** `So sánh GPT và BERT về kiến trúc và ứng dụng.`
- With-memory response (752 tokens): GPT (Generative Pre-trained Transformer) và BERT (Bidirectional Encoder Representations from Transformers) là hai mô hình nổi bật trong lĩnh vực xử lý ngôn ngữ tự nhiên (NLP), mỗi mô hình có kiến trúc
- No-memory response (688 tokens): GPT (Generative Pre-trained Transformer) và BERT (Bidirectional Encoder Representations from Transformers) là hai mô hình ngôn ngữ mạnh mẽ dựa trên kiến trúc Transformer, nhưng chúng có những khác biệ

**Turn 5:** `Tóm tắt ngắn gọn toàn bộ cuộc hội thoại này.`
- With-memory response (316 tokens): Trong cuộc hội thoại này, chúng ta đã thảo luận về một số chủ đề liên quan đến trí tuệ nhân tạo và deep learning:

1. **Lịch sử trí tuệ nhân tạo**: Đã tóm tắt các giai đoạn phát triển AI từ năm 1950 đ
- No-memory response (24 tokens): Xin hãy cung cấp nội dung cuộc hội thoại mà bạn muốn tóm tắt, để tôi có thể giúp bạn!

**Evaluation:** PASS ✅
- Found keywords: ['AI', 'Deep Learning']

---

### Scenario 10: Semantic Retrieval – Git FAQ
**Category:** semantic retrieval

#### Turns:

**Turn 1:** `Tôi muốn undo commit cuối cùng trong Git nhưng giữ lại changes.`
- With-memory response (83 tokens): Để undo commit cuối cùng trong Git nhưng giữ lại các thay đổi, bạn có thể sử dụng lệnh sau:

```bash
git reset --soft HEAD~1
```

Lệnh này sẽ đưa commit cuối cùng về trạng thái chưa được commit, nhưng
- No-memory response (200 tokens): Để **undo** commit cuối cùng trong Git mà vẫn giữ lại các thay đổi (changes) trong staging area, bạn có thể sử dụng lệnh sau:

```bash
git reset --soft HEAD~1
```

Lệnh này sẽ di chuyển HEAD về commit

**Turn 2:** `Theo kiến thức của bạn, cách làm chính xác là gì?`
- With-memory response (110 tokens): Cách làm chính xác để undo commit cuối cùng trong Git mà vẫn giữ lại các thay đổi là sử dụng lệnh:

```bash
git reset --soft HEAD~1
```

Lệnh này sẽ đưa commit cuối cùng về trạng thái chưa được commit
- No-memory response (264 tokens): Cách làm chính xác phụ thuộc vào ngữ cảnh và lĩnh vực cụ thể mà bạn đang đề cập. Dưới đây là một số ví dụ về cách làm chính xác trong các lĩnh vực khác nhau:

1. **Nấu ăn**: Để làm một món ăn ngon, bạ

**Evaluation:** PASS ✅
- Found keywords: ['reset', 'soft']

---

## Metrics Analysis

### Token Efficiency

| Metric | No-Memory | With-Memory |
|--------|-----------|-------------|
| Total tokens (response) | 8226 | 5462 |
| Avg tokens/scenario | 822 | 546 |

### Memory Hit Rate

| Category | Scenarios | Passed | Hit Rate |
|----------|-----------|--------|----------|
| profile recall | 3 | 3 | 100% |
| conflict update | 2 | 2 | 100% |
| episodic recall | 2 | 2 | 100% |
| semantic retrieval | 2 | 1 | 50% |
| trim/token budget | 1 | 1 | 100% |

### Token Budget Breakdown

- **Model:** gpt-4o-mini (128K context)
- **Total memory budget:** 25600 tokens (20% of context)
- **Short-term allocation:** 10% = 12800 tokens
- **Long-term allocation:** 4% = 5120 tokens
- **Episodic allocation:** 3% = 3840 tokens
- **Semantic allocation:** 3% = 3840 tokens

## Reflection — Privacy & Limitations

### 1. Memory nào giúp agent nhất?

**Long-term profile memory** là hữu ích nhất vì nó cho phép agent nhớ user preferences
và thông tin cá nhân qua các sessions. Episodic memory cũng rất hữu ích khi user hỏi về
trải nghiệm trước đó.

### 2. Memory nào rủi ro nhất nếu retrieve sai?

**Long-term profile memory** rủi ro nhất vì nếu lưu sai fact (ví dụ: dị ứng sai),
agent sẽ liên tục đưa ra gợi ý nguy hiểm. Semantic memory cũng rủi ro nếu retrieve
document không liên quan, gây hallucination.

### 3. Privacy & GDPR Concerns

- **PII Storage:** Profile memory lưu tên, tuổi, địa chỉ, dị ứng — đây là PII nhạy cảm.
  Cần explicit consent trước khi lưu.
- **Right to be Forgotten:** Hệ thống hiện tại hỗ trợ `delete_key()` và `clear()` cho mỗi
  memory backend. Trong production cần propagate deletion đến tất cả copies.
- **TTL:** Profile facts nên có TTL (ví dụ: preferences 90 ngày, session data 7 ngày)
  để tự động cleanup dữ liệu cũ.
- **Data Minimization:** Chỉ extract và lưu facts thực sự cần thiết, không lưu toàn bộ
  conversation verbatim.
- **Consent Management:** Cần mechanism để user opt-in/opt-out memory storage.

### 4. Nếu user yêu cầu xóa memory

Cần xóa ở **tất cả 4 backends:**
- Short-term: clear buffer
- Long-term: delete từ JSON/KV store
- Episodic: remove episodes liên quan
- Semantic: delete documents từ ChromaDB

Trong multi-agent system, deletion request phải propagate đến tất cả agents có copy
(Federated Forgetting).

### 5. Limitations kỹ thuật

1. **Keyword-based episodic search:** Hiện tại dùng keyword overlap thay vì
   semantic similarity, miss nhiều trường hợp paraphrase.
2. **LLM-based extraction unreliable:** JSON parsing từ LLM output có thể fail,
   cần better error handling và validation schema.
3. **No TTL implementation:** Facts không tự expire, có thể outdated.
4. **Single-user design:** Không có user isolation, khó scale multi-tenant.
5. **Cold start problem:** Semantic memory trống khi bắt đầu, cần seed data.
6. **Context window waste:** Khi memory lớn, phần lớn budget dùng cho memory
   context thay vì task-relevant information.
