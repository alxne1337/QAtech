from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud
from ..database import get_db
from ..dependencies import get_answer_or_404, get_question_or_404
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/questions/{question_id}/answers", response_model=schemas.Answer, status_code=status.HTTP_201_CREATED)
def create_answer_for_question(
    question_id: int, 
    answer: schemas.AnswerCreate, 
    db: Session = Depends(get_db)
):
    get_question_or_404(question_id, db)
    
    try:
        db_answer = crud.create_answer_for_question(db=db, answer=answer, question_id=question_id)
        if db_answer is None:
            logger.error(f"Failed to create answer for question ID {question_id}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create answer"
            )
        logger.info(f"Created answer with ID {db_answer.id} for question ID {question_id}")
        return db_answer
    except Exception as e:
        logger.error(f"Error creating answer: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )


@router.get("/{answer_id}", response_model=schemas.Answer)
def read_answer(answer: schemas.Answer = Depends(get_answer_or_404)):
    return answer


@router.delete("/{answer_id}", status_code=status.HTTP_200_OK)
def delete_answer(answer_id: int, db: Session = Depends(get_db)):
    try:
        if not crud.delete_answer(db, answer_id=answer_id):
            logger.warning(f"Attempt to delete non-existent answer with ID {answer_id}")
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Answer not found"
            )
        logger.info(f"Deleted answer with ID {answer_id}")
        return {"message": "Answer deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting answer: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )