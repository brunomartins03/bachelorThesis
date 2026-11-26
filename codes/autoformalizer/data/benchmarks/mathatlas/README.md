---
dataset_info:
  features:
  - name: file_id
    dtype: large_string
  - name: block_start
    dtype: int64
  - name: block_end
    dtype: int64
  - name: identifier
    dtype: large_string
  - name: type
    dtype: large_string
  - name: text
    dtype: large_string
  - name: names
    list: string
  - name: entity_references
    list: string
  - name: object_references
    list: string
  - name: local_variable_references
    list: string
  - name: object_links
    list:
      list: string
  - name: entity_links
    list: string
  - name: item_start
    dtype: int64
  - name: item_end
    dtype: int64
  - name: proof_link
    dtype: large_string
  - name: mathlib_links
    list:
    - name: augmented_query
      dtype: string
    - name: grounded_match
      struct:
      - name: distance
        dtype: float64
      - name: docstring
        dtype: string
      - name: informal_description
        dtype: string
      - name: informal_name
        dtype: string
      - name: kind
        dtype: string
      - name: module_name
        list: string
      - name: name
        list: string
      - name: signature
        dtype: string
      - name: start
        dtype: 'null'
      - name: stop
        dtype: 'null'
      - name: type
        dtype: string
      - name: value
        dtype: string
    - name: grounded_reasoning
      dtype: string
    - name: name
      dtype: string
    - name: retrieved_candidates
      list:
        list: string
  - name: found_mathlib_link
    dtype: bool
  - name: uuid
    dtype: large_string
  splits:
  - name: test
    num_bytes: 57076499
    num_examples: 35566
  - name: hard
    num_bytes: 1257561
    num_examples: 698
  download_size: 39937020
  dataset_size: 58334060
configs:
- config_name: default
  data_files:
  - split: test
    path: data/test-*
  - split: hard
    path: data/hard-*
---
