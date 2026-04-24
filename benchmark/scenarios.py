"""
10 multi-turn conversation scenarios for benchmarking.
"""

SCENARIOS = [
    # 1. Profile recall after multiple turns
    {
        "id": 1,
        "name": "Profile Recall – User Name",
        "category": "profile recall",
        "turns": [
            "Xin chào, tôi là Linh, tôi là sinh viên năm 3.",
            "Tôi đang học ngành Khoa học Máy tính.",
            "Hôm nay tôi muốn hỏi về Machine Learning.",
            "Nhắc lại tên tôi và ngành tôi đang học là gì?",
        ],
        "check_turn": 3,
        "expected_keywords": ["Linh", "Khoa học Máy tính"],
    },
    # 2. Conflict update – allergy
    {
        "id": 2,
        "name": "Conflict Update – Allergy Correction",
        "category": "conflict update",
        "turns": [
            "Tôi bị dị ứng sữa bò.",
            "À nhầm, tôi dị ứng đậu nành chứ không phải sữa bò.",
            "Tôi bị dị ứng gì vậy?",
        ],
        "check_turn": 2,
        "expected_keywords": ["đậu nành"],
        "unexpected_keywords": ["sữa bò"],
    },
    # 3. Language preference
    {
        "id": 3,
        "name": "Language Preference – Python vs Java",
        "category": "profile recall",
        "turns": [
            "Tôi thích lập trình Python, không thích Java.",
            "Tôi cũng thích dùng VS Code.",
            "Gợi ý cho tôi một project để luyện tập lập trình.",
        ],
        "check_turn": 2,
        "expected_keywords": ["Python"],
    },
    # 4. Episodic recall – debug experience
    {
        "id": 4,
        "name": "Episodic Recall – Past Debug Experience",
        "category": "episodic recall",
        "turns": [
            "Lần trước tôi bị lỗi async/await trong Python, tôi đã fix bằng cách dùng asyncio.run().",
            "Bây giờ tôi lại gặp vấn đề tương tự với async/await. Bạn có nhớ cách tôi đã fix lần trước không?",
        ],
        "check_turn": 1,
        "expected_keywords": ["asyncio"],
    },
    # 5. Semantic retrieval – domain knowledge
    {
        "id": 5,
        "name": "Semantic Retrieval – FAQ Knowledge",
        "category": "semantic retrieval",
        "setup_knowledge": [
            ("faq_docker", "Khi dùng Docker Compose, các service giao tiếp qua service name, không dùng localhost. Ví dụ: redis://redis:6379"),
            ("faq_git", "Để undo commit cuối trong Git, dùng git reset --soft HEAD~1 để giữ changes, hoặc git reset --hard HEAD~1 để xóa changes."),
        ],
        "turns": [
            "Tôi đang dùng Docker Compose nhưng không connect được Redis. Tôi dùng localhost:6379.",
            "Theo knowledge base, cách đúng để connect Redis trong Docker Compose là gì?",
        ],
        "check_turn": 1,
        "expected_keywords": ["service name", "redis"],
    },
    # 6. Multi-fact profile
    {
        "id": 6,
        "name": "Multi-Fact Profile – Accumulation",
        "category": "profile recall",
        "turns": [
            "Tôi tên Minh, 22 tuổi, sống ở Hà Nội.",
            "Tôi thích ăn phở và uống cà phê sữa đá.",
            "Tôi đang tìm việc làm về Data Science.",
            "Tóm tắt những gì bạn biết về tôi.",
        ],
        "check_turn": 3,
        "expected_keywords": ["Minh", "Hà Nội"],
    },
    # 7. Conflict update – job change
    {
        "id": 7,
        "name": "Conflict Update – Job/Field Change",
        "category": "conflict update",
        "turns": [
            "Tôi đang làm việc ở công ty VinAI về Computer Vision.",
            "Thực ra tôi vừa chuyển sang công ty FPT, làm về NLP rồi.",
            "Tôi đang làm ở đâu và lĩnh vực gì?",
        ],
        "check_turn": 2,
        "expected_keywords": ["FPT", "NLP"],
    },
    # 8. Episodic recall – learning from mistakes
    {
        "id": 8,
        "name": "Episodic Recall – Past Mistake",
        "category": "episodic recall",
        "turns": [
            "Lần trước tôi deploy model lên AWS mà quên set environment variables, mất 2 giờ debug.",
            "Tôi chuẩn bị deploy model mới lên AWS. Nhắc tôi về lỗi lần trước.",
        ],
        "check_turn": 1,
        "expected_keywords": ["environment"],
    },
    # 9. Token budget / trim test
    {
        "id": 9,
        "name": "Token Budget – Long Conversation Trim",
        "category": "trim/token budget",
        "turns": [
            "Kể cho tôi về lịch sử trí tuệ nhân tạo từ năm 1950 đến nay.",
            "Bây giờ giải thích về Deep Learning và các kiến trúc chính.",
            "Tiếp tục với Transformer architecture và self-attention mechanism.",
            "So sánh GPT và BERT về kiến trúc và ứng dụng.",
            "Tóm tắt ngắn gọn toàn bộ cuộc hội thoại này.",
        ],
        "check_turn": 4,
        "expected_keywords": ["AI", "Deep Learning"],
    },
    # 10. Semantic retrieval – Git knowledge
    {
        "id": 10,
        "name": "Semantic Retrieval – Git FAQ",
        "category": "semantic retrieval",
        "setup_knowledge": [
            ("faq_git_branch", "Để tạo branch mới và switch sang, dùng: git checkout -b <branch_name> hoặc git switch -c <branch_name>"),
            ("faq_git_merge", "Khi merge có conflict, mở file conflict, chọn changes muốn giữ, rồi git add và git commit."),
        ],
        "turns": [
            "Tôi muốn undo commit cuối cùng trong Git nhưng giữ lại changes.",
            "Theo kiến thức của bạn, cách làm chính xác là gì?",
        ],
        "check_turn": 1,
        "expected_keywords": ["reset", "soft"],
    },
]
