from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud
from ..database import get_db
from ..dependencies import get_question_or_404
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/", response_model=List[schemas.Question])
def read_questions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    try:
        questions = crud.get_questions(db, skip=skip, limit=limit)
        logger.info(f"Retrieved {len(questions)} questions")
        return questions
    except Exception as e:
        logger.error(f"Error retrieving questions: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.post("/", response_model=schemas.Question, status_code=status.HTTP_201_CREATED)
def create_question(question: schemas.QuestionCreate, db: Session = Depends(get_db)):
    try:
        db_question = crud.create_question(db=db, question=question)
        logger.info(f"Created question with ID {db_question.id}")
        return db_question
    except Exception as e:
        logger.error(f"Error creating question: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.get("/{question_id}", response_model=schemas.QuestionWithAnswers)
def read_question(question: schemas.Question = Depends(get_question_or_404)):
    return question


@router.delete("/{question_id}", status_code=status.HTTP_200_OK)
def delete_question(question_id: int, db: Session = Depends(get_db)):
    try:
        if not crud.delete_question(db, question_id=question_id):
            logger.warning(f"Attempt to delete non-existent question with ID {question_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Question not found"
            )
        logger.info(f"Deleted question with ID {question_id}")
        return {"message": "Question deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting question: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )