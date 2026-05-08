# DummyDataGenerator — S-Semi 반도체 시료 주문 시스템 더미 데이터 생성기

> **SampleOrderSystem PoC 모듈** — 테스트용 더미 데이터를 생성하여 JSON 파일에 누적 저장하는 도구

---

## 목차

- [프로젝트 개요](#프로젝트-개요)
- [시스템 도메인](#시스템-도메인)
- [프로젝트 구조](#프로젝트-구조)
- [설치 및 실행](#설치-및-실행)
- [사용법](#사용법)
- [출력 데이터 형식](#출력-데이터-형식)
- [테스트](#테스트)
- [모듈 설계](#모듈-설계)
- [개발 방법론](#개발-방법론)

---

## 프로젝트 개요

이 프로젝트는 가상의 반도체 회사 **S-Semi**의 시료 생산주문관리 시스템(`SampleOrderSystem`) 개발을 위한 PoC(Proof of Concept) 모듈입니다.

**역할:** 시스템 통합 테스트 및 개발 검증에 사용할 더미 데이터(시료, 주문, 재고)를 생성하고, 지정된 JSON 파일에 누적 저장합니다.

### SampleOrderSystem PoC 모듈 구성

| 모듈 | 저장소 | 역할 |
|------|--------|------|
| **DummyDataGenerator** | 현재 저장소 | 테스트용 더미 데이터 생성 |
| ConsoleMVC | ConsoleMVC-YoonChangheum-22094435 | 콘솔 기반 MVC 패턴 구현 |
| DataPersistence | DataPersistence-YoonChangheum-22094435 | 데이터 저장/불러오기 처리 |
| DataMonitor | DataMonitor-YoonChangheum-22094435 | 데이터 모니터링/조회 |

---

## 시스템 도메인

### 핵심 엔티티

#### 시료 (Sample)
반도체 시료. 시스템에 등록된 시료만 주문 가능합니다.

| 필드 | 타입 | 설명 | 제약 |
|------|------|------|------|
| `sample_id` | str | 시료 고유 ID | 필수 |
| `name` | str | 시료 이름 (예: GaAs-100) | 필수 |
| `avg_production_time` | int | 평균 생산 시간 (분) | > 0 |
| `yield_rate` | float | 수율 (정상 시료 / 총 생산 시료) | 0 < y ≤ 1.0 |

> **수율 예시:** 100개 생산 중 90개 정상 → `yield_rate = 0.9`

#### 주문 (Order)
시료 생산 주문. 아래 상태 흐름을 따릅니다.

```
RESERVED → (승인) → CONFIRMED 또는 PRODUCING
         → (거절) → REJECTED
PRODUCING → (생산완료) → CONFIRMED
CONFIRMED → (출고) → RELEASE
```

| 필드 | 타입 | 설명 | 제약 |
|------|------|------|------|
| `order_id` | str | 주문 고유 ID | 필수 |
| `sample_id` | str | 대상 시료 ID | 필수 |
| `customer_name` | str | 고객명 | 필수 |
| `quantity` | int | 주문 수량 | > 0 |
| `status` | str | 주문 상태 | 아래 5가지 중 하나 |

**주문 상태:**

| 상태 | 의미 |
|------|------|
| `RESERVED` | 주문 접수 |
| `REJECTED` | 주문 거절 |
| `PRODUCING` | 승인 완료, 재고 부족으로 생산 중 |
| `CONFIRMED` | 승인 완료, 출고 대기 |
| `RELEASE` | 출고 완료 |

#### 재고 (Inventory)
시료별 현재 재고 수량.

| 필드 | 타입 | 설명 | 제약 |
|------|------|------|------|
| `sample_id` | str | 시료 ID | 필수 |
| `stock_quantity` | int | 현재 재고 수량 | ≥ 0 |

### 생산량 공식

```
실 생산량 = ceil(부족분 / (수율 × 0.9))
```

수율의 90%만 활용하여 안전 마진을 확보합니다.

---

## 프로젝트 구조

```
DummyDataGenerator-YoonChangheum-22094435/
│
├── src/
│   ├── __init__.py
│   ├── models.py               # 도메인 데이터 클래스 (Sample, Order, Inventory)
│   ├── generators.py           # 더미 데이터 생성기 (SampleGenerator 등)
│   ├── file_writer.py          # JSON 파일 누적 저장 (JsonFileWriter)
│   ├── dummy_data_generator.py # 전체 흐름 조율 (DummyDataGenerator)
│   └── cli.py                  # CLI 인터페이스 (argparse)
│
├── tests/
│   ├── __init__.py
│   ├── test_models.py          # 도메인 모델 테스트 (17개)
│   ├── test_generators.py      # 생성기 테스트 (22개)
│   ├── test_file_writer.py     # 파일 Writer 테스트 (9개)
│   ├── test_dummy_data_generator.py  # 통합 테스트 (11개)
│   └── test_cli.py             # CLI 테스트 (9개)
│
├── main.py                     # 실행 진입점
├── requirements.txt
├── .gitignore
├── CLAUDE.md
└── PRD.md
```

---

## 설치 및 실행

### 요구사항

- Python 3.10 이상

### 설치

```bash
git clone https://github.com/changheum/DummyDataGenerator-YoonChangheum-22094435.git
cd DummyDataGenerator-YoonChangheum-22094435
pip install -r requirements.txt
```

---

## 사용법

### 기본 실행

```bash
python main.py --output <출력파일경로> [--samples <시료수>] [--orders <주문수>]
```

### 옵션

| 옵션 | 필수 | 기본값 | 설명 |
|------|------|--------|------|
| `--output` | ✅ | — | 출력 JSON 파일 경로 |
| `--samples` | ❌ | 10 | 생성할 시료 수 |
| `--orders` | ❌ | 20 | 생성할 주문 수 |

### 예시

```bash
# 기본값으로 실행 (시료 10개, 주문 20개)
python main.py --output data.json

# 시료 5개, 주문 30개 생성
python main.py --output data.json --samples 5 --orders 30

# 같은 파일에 반복 실행하면 데이터가 누적됩니다
python main.py --output data.json --samples 5 --orders 10
python main.py --output data.json --samples 5 --orders 10
# → 결과: samples 10개, orders 20개 누적
```

### 실행 결과

```
Done: 5 samples, 30 orders -> data.json
```

---

## 출력 데이터 형식

출력 파일은 JSON 형식이며, 반복 실행 시 기존 데이터에 누적 추가됩니다.

```json
{
  "samples": [
    {
      "sample_id": "S9980AAE4",
      "name": "AlGaAs-200",
      "avg_production_time": 315,
      "yield_rate": 0.55
    }
  ],
  "orders": [
    {
      "order_id": "OA1B2C3D4",
      "sample_id": "S9980AAE4",
      "customer_name": "KAIST",
      "quantity": 120,
      "status": "RESERVED"
    }
  ],
  "inventories": [
    {
      "sample_id": "S9980AAE4",
      "stock_quantity": 430
    }
  ]
}
```

### 생성 데이터 범위

| 항목 | 범위 |
|------|------|
| 시료 이름 | GaAs/InP/SiGe/GaN/AlGaAs/InGaAs/SiC/Ge + 100/200/300/NPN/PNP/MESA/HEMT/LED 조합 |
| 평균 생산 시간 | 30 ~ 480 분 |
| 수율 | 0.50 ~ 1.00 |
| 주문 수량 | 1 ~ 500 |
| 주문 상태 | RESERVED/REJECTED/PRODUCING/CONFIRMED/RELEASE 중 랜덤 |
| 재고 수량 | 0 ~ 1000 |

---

## 테스트

### 전체 테스트 실행

```bash
pytest
```

### 커버리지 포함 실행

```bash
pytest --cov=src --cov-report=term-missing
```

### 특정 테스트 파일 실행

```bash
pytest tests/test_models.py -v
pytest tests/test_generators.py -v
pytest tests/test_file_writer.py -v
pytest tests/test_dummy_data_generator.py -v
pytest tests/test_cli.py -v
```

### 특정 테스트 단건 실행

```bash
pytest tests/test_models.py::TestSample::test_should_create_sample_with_valid_fields -v
```

### 테스트 현황

| 테스트 파일 | 테스트 수 | 커버리지 |
|------------|---------|---------|
| test_models.py | 17 | 100% |
| test_generators.py | 22 | 100% |
| test_file_writer.py | 9 | 100% |
| test_dummy_data_generator.py | 11 | 100% |
| test_cli.py | 9 | 100% |
| **합계** | **68** | **100%** |

---

## 모듈 설계

### 의존 관계

```
main.py
  └── src/cli.py (CLI 파싱 및 실행)
        └── src/dummy_data_generator.py (흐름 조율)
              ├── src/generators.py (데이터 생성)
              │     └── src/models.py (도메인 모델)
              └── src/file_writer.py (파일 저장)
```

### 각 모듈 역할

#### `src/models.py`
- `Sample`, `Order`, `Inventory` dataclass 정의
- `__post_init__`에서 필드 유효성 검사
- `ORDER_STATUSES` 상수 (허용 상태 목록)

#### `src/generators.py`
- `SampleGenerator.generate(count)` → `list[Sample]`
- `OrderGenerator.generate(count, sample_ids)` → `list[Order]`
- `InventoryGenerator.generate(sample_ids)` → `list[Inventory]`
- 각 Generator는 UUID 기반 고유 ID 부여

#### `src/file_writer.py`
- `JsonFileWriter.append(file_path, data)` → 파일 없으면 생성, 있으면 기존 배열에 extend
- `_load()` / `_save()` 로 읽기·쓰기 관심사 분리

#### `src/dummy_data_generator.py`
- `DummyDataGenerator.generate_and_save(output_path, sample_count, order_count)`
- Generator → `dataclasses.asdict()` 직렬화 → FileWriter 연결

#### `src/cli.py`
- `create_parser()` — argparse 설정 반환
- `run(args)` — 파싱 후 `DummyDataGenerator` 호출

---

## 개발 방법론

### TDD (Test-Driven Development)

모든 기능은 **Red → Green → Refactor** 사이클로 개발되었습니다.

```
1. RED    : 실패하는 테스트 작성
2. GREEN  : 테스트를 통과하는 최소 구현
3. REFACTOR: 코드 정리 (동작 변경 없음)
```

### Phase별 개발 이력

| Phase | 내용 | 테스트 수 | 누적 커버리지 |
|-------|------|---------|------------|
| Phase 1 | 도메인 모델 (Sample/Order/Inventory) | 17 | 100% |
| Phase 2 | 더미 데이터 생성기 | +22 = 39 | 100% |
| Phase 3 | JSON 파일 Writer | +9 = 48 | 100% |
| Phase 4 | 통합 진입점 + CLI | +20 = 68 | 100% |
