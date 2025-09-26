
import torch
from torch.utils.data import Dataset, DataLoader
from transformers import (
    BertTokenizer, 
    BertForSequenceClassification, 
    AdamW,
    get_linear_schedule_with_warmup
)

class SentimentDataset(Dataset):
    """
    Custom PyTorch Dataset for sentiment analysis.
    It tokenizes texts and prepares them for the BERT model.
    """
    def __init__(self, texts, labels, tokenizer, max_len):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, item):
        text = str(self.texts[item])
        label = self.labels[item]

        encoding = self.tokenizer.encode_plus(
            text,
            add_special_tokens=True,
            max_length=self.max_len,
            return_token_type_ids=False,
            padding='max_length',
            truncation=True,
            return_attention_mask=True,
            return_tensors='pt',
        )

        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

class BERTSentimentAnalyzer:
    def __init__(self, model_name='bert-base-uncased', num_classes=2):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.tokenizer = BertTokenizer.from_pretrained(model_name)
        self.model = BertForSequenceClassification.from_pretrained(
            model_name, 
            num_labels=num_classes
        )
        self.model.to(self.device)
    
    def create_data_loader(self, texts, labels, batch_size=16, max_len=128):
        dataset = SentimentDataset(texts, labels, self.tokenizer, max_len)
        return DataLoader(dataset, batch_size=batch_size, shuffle=True)