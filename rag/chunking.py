import json
from langchain.text_splitter import RecursiveCharacterTextSplitter


class RecursiveQASplitter:

    def __init__(self, chunk_size=300, chunk_overlap=60,
                 separators=None, length_function=len):
        if separators is None:
            separators = ["\n\n", "\n", ". ", " ", ""]

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=separators,
            length_function=length_function
        )

    def split_qa_pairs(self, qa_pairs):
        chunked_data = []

        for item in qa_pairs:
            full_text = item.get("text", "")
            qtype = item.get("qtype", "")

            try:
                answer_start_index = full_text.index("Answer:")
                question_part = full_text[:answer_start_index].strip()
                answer_part = full_text[answer_start_index:].strip()
                parent_question = question_part.replace("Question:", "").strip()

            except ValueError:
                chunked_data.append({
                    "parent_question": full_text.replace("Question:", "").strip(),
                    "text": full_text,
                    "qtype": qtype
                })
                continue

            answer_chunks = self.text_splitter.split_text(answer_part)

            if answer_chunks:
                first_chunk = f"{question_part}\n{answer_chunks[0]}"
                chunked_data.append({
                    "parent_question": parent_question,
                    "text": first_chunk,
                    "qtype": qtype
                })

                for chunk_text in answer_chunks[1:]:
                    chunked_data.append({
                        "parent_question": parent_question,
                        "text": chunk_text,
                        "qtype": qtype
                    })

        return chunked_data

